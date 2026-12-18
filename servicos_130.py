"""Serviços de apoio da versão 1.3.0: pré-voo, simulação, backups, relatório e atualizações."""
import datetime
import hashlib
import html
import json
import os
import re
import shutil
import urllib.request
from pathlib import Path

SUPPORTED_FILES=('.exe','.msi','.zip','.7z','.rar','.tar','.gz','.bz2','.xz')
ARCHIVE_FILES=('.zip','.7z','.rar','.tar','.gz','.bz2','.xz')
ACTIONS=('Instalar','Extrair','Extrair e instalar')
ACTION_KEYS={'Instalar':'action_install','Extrair':'action_extract','Extrair e instalar':'action_extract_install'}
BACKUP_RE=re.compile(r'^catalogo-(\d{8})-(\d{6})-(\d+)-(.+)\.json$')
REASON_KEYS={
    'antes-remover':'backups_reason_before_remove',
    'antes-importar':'backups_reason_before_import',
    'antes-pasta-raiz':'backups_reason_before_root',
    'antes-restauracao':'backups_reason_before_restore',
}

def _human_size(value):
    value=float(value or 0)
    if value>=1024**3:return f'{value/1024**3:.1f} GB'
    return f'{value/1024**2:.0f} MB'

def _valid_relative(root,relative):
    root=Path(root).resolve()
    rel=str(relative or '').strip()
    if not rel or Path(rel).is_absolute():return False
    try:return (root/rel).resolve().is_relative_to(root)
    except (OSError,ValueError):return False

def preflight_jobs(jobs,tr):
    errors=[];warnings=[]
    for _n,item in jobs:
        name=str(item.get('name') or Path(str(item.get('source',''))).name or '?')
        source=str(item.get('source','')).strip()
        suffix=Path(source).suffix.lower()
        if not source or not Path(source).is_file():
            errors.append(tr('preflight_error_source_missing',name=name,source=source or '—'))
            continue
        if suffix not in SUPPORTED_FILES:
            errors.append(tr('preflight_error_source_format',name=name))
        action=str(item.get('action',''))
        if action not in ACTIONS:
            errors.append(tr('preflight_error_action',name=name))
        dest_raw=str(item.get('dest','')).strip()
        if action!='Instalar':
            if not dest_raw:
                errors.append(tr('preflight_error_dest_required',name=name,action=tr(ACTION_KEYS.get(action,'action_install'))))
            else:
                dest=Path(dest_raw)
                probe=dest
                while not probe.exists() and probe.parent!=probe:probe=probe.parent
                if not probe.exists() or not probe.is_dir():
                    errors.append(tr('preflight_error_dest_drive',name=name,dest=dest_raw))
                else:
                    if not os.access(probe,os.W_OK):
                        errors.append(tr('preflight_error_dest_permission',name=name,dest=dest_raw))
                    try:
                        free=shutil.disk_usage(probe).free
                        try:source_size=Path(source).stat().st_size
                        except OSError:source_size=0
                        if free<200*1024*1024 or (source_size and free<source_size):
                            warnings.append(tr('preflight_warn_free_space',name=name,free=_human_size(free)))
                    except OSError:pass
                    if dest.exists() and dest.is_dir():
                        warnings.append(tr('preflight_warn_dest_exists',name=name,dest=dest_raw))
                if item.get('desktop') or item.get('startmenu'):
                    portable=str(item.get('portable','')).strip()
                    if not portable or not _valid_relative(dest_raw,portable) or Path(portable).suffix.lower()!='.exe':
                        errors.append(tr('preflight_error_shortcuts_config',name=name))
                if action=='Extrair e instalar':
                    if not _valid_relative(dest_raw,str(item.get('inner',''))):
                        errors.append(tr('preflight_error_inner_invalid',name=name))
        if suffix=='.exe' and action=='Instalar' and not str(item.get('args','')).strip():
            warnings.append(tr('preflight_warn_exe_no_args',name=name))
    return errors,warnings

def simulate_jobs(jobs,tr,logs_dir):
    out=[]
    for index,(_n,item) in enumerate(jobs,1):
        name=str(item.get('name') or '?');action=str(item.get('action',''))
        source=str(item.get('source',''));dest=str(item.get('dest',''))
        args=str(item.get('args','')).strip()
        header=tr('simulate_item_header',index=index,name=name,action=tr(ACTION_KEYS.get(action,'action_install')))
        lines=[]
        suffix=Path(source).suffix.lower()
        if action=='Instalar':
            if suffix=='.msi':
                log_name=''.join('_' if c in '<>:"/\\|?*' else c for c in name).strip()[:80] or 'instalacao'
                log_path=str(Path(logs_dir)/(log_name+'.msi.log'))
                mode='/quiet' if item.get('silent',True) else '/passive'
                command=f'msiexec.exe /i "{source}" {mode} /norestart /log "{log_path}"'
                if args:command+=' '+args
                lines.append(tr('simulate_msi',command=command))
            else:
                command=f'"{source}"'+((' '+args) if args else '')
                lines.append(tr('simulate_exe',command=command))
        else:
            lines.append(tr('simulate_extract',source=source,dest=dest))
            if str(item.get('password','')) or str(item.get('password_enc','')):
                lines.append(tr('simulate_password_hidden'))
            if action=='Extrair e instalar':
                inner=str(item.get('inner',''))
                lines.append(tr('simulate_extract_install',source=source,dest=dest,inner=inner))
            targets=[]
            if item.get('desktop'):targets.append(tr('simulate_shortcut_desktop'))
            if item.get('startmenu'):targets.append(tr('simulate_shortcut_startmenu'))
            if targets:lines.append(tr('simulate_shortcuts',targets=', '.join(targets)))
        if item.get('profile_name'):
            lines.append(tr('simulate_profile',name=item['profile_name']))
        out.append({'header':header,'lines':lines})
    return out

def backup_reason_label(reason,tr):
    if reason.startswith('manual-'):return tr('backups_reason_manual',label=reason[7:].replace('-',' '))
    return tr(REASON_KEYS.get(reason,'backups_reason_unknown'),reason=reason)

def list_backups(backups_dir):
    entries=[]
    try:files=list(Path(backups_dir).glob('catalogo-*.json'))
    except OSError:return entries
    for path in files:
        try:mtime=path.stat().st_mtime
        except OSError:continue
        match=BACKUP_RE.match(path.name)
        reason=match.group(4) if match else 'desconhecido'
        entries.append({'path':path,'when':datetime.datetime.fromtimestamp(mtime),'reason':reason})
    entries.sort(key=lambda e:e['when'],reverse=True)
    return entries

def read_backup(path):
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data,list) or not all(isinstance(i,dict) and all(k in i for k in ('name','source','action')) for i in data):
        raise ValueError('Catálogo inválido.')
    return data

def sha256_file(path):
    digest=hashlib.sha256()
    with Path(path).open('rb') as handle:
        for chunk in iter(lambda:handle.read(1024*1024),b''):digest.update(chunk)
    return digest.hexdigest()

def format_duration(seconds):
    try:seconds=max(0.0,float(seconds))
    except (TypeError,ValueError):return '—'
    if seconds<60:return f'{seconds:.1f} s'
    minutes=int(seconds//60);rest=seconds-minutes*60
    return f'{minutes} min {rest:.0f} s'

def build_report(records,fmt,tr,version):
    now=datetime.datetime.now().isoformat(timespec='seconds')
    rows=[];hash_cache={}
    counts={'success':0,'warning':0,'error':0}
    for record in records:
        status=str(record.get('status',''))
        if status in counts:counts[status]+=1
        source=str(record.get('source',''))
        digest=''
        if source and Path(source).is_file():
            if source not in hash_cache:
                try:hash_cache[source]=sha256_file(source)
                except OSError:hash_cache[source]=tr('report_unavailable')
            digest=hash_cache[source]
        rows.append({
            'when':record.get('timestamp',''),'item':record.get('name',''),'action':record.get('action',''),
            'status':status,'duration':format_duration(record.get('duration',0)),
            'exit_code':record.get('exit_code',''),'source':source,'sha256':digest or tr('report_unavailable'),
            'message':record.get('message',''),'log':record.get('logfile',''),
        })
    title=tr('report_title_text',version=version);generated=tr('report_generated',when=now)
    summary=[(tr('report_total'),len(rows)),(tr('report_success'),counts['success']),(tr('report_warnings'),counts['warning']),(tr('report_errors'),counts['error'])]
    if fmt=='json':
        payload={'title':title,'version':version,'generated_at':now,'summary':{'total':len(rows),'success':counts['success'],'warning':counts['warning'],'error':counts['error']},'records':rows}
        return json.dumps(payload,ensure_ascii=False,indent=2)
    if fmt=='md':
        lines=[f'# {title}','',f'_{generated}_','','## '+tr('report_summary'),'']
        lines += [f'- **{label}:** {value}' for label,value in summary]
        lines += ['',f'| {tr("report_col_date")} | {tr("report_col_item")} | {tr("report_col_action")} | {tr("report_col_status")} | {tr("report_col_duration")} | {tr("report_col_code")} | {tr("report_col_source")} | {tr("report_col_hash")} |',
                  '| --- | --- | --- | --- | --- | --- | --- | --- |']
        for r in rows:
            esc=lambda value:str(value).replace('|','\\|').replace('\n',' ')
            lines.append('| '+' | '.join(esc(r[k]) for k in ('when','item','action','status','duration','exit_code','source','sha256'))+' |')
        lines += ['',f'## {tr("report_col_message")}','']
        for r in rows:
            lines.append(f'- **{r["item"]}** ({r["when"]}): {r["message"]}')
        lines += ['',f'_{tr("report_footer")}_']
        return '\n'.join(lines)
    # HTML
    def e(value):return html.escape(str(value or ''))
    rows_html=''.join(
        '<tr>'+''.join(f'<td>{e(r[k])}</td>' for k in ('when','item','action','status','duration','exit_code','source','sha256','message'))+'</tr>'
        for r in rows
    )
    summary_html=''.join(f'<span class="chip"><b>{e(label)}:</b> {e(value)}</span>' for label,value in summary)
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>{e(title)}</title>
<style>
body{{font-family:Segoe UI,Arial,sans-serif;background:#F2F6F5;color:#102A2E;margin:32px;line-height:1.45}}
h1{{margin:0 0 6px;font-size:26px}} .meta{{color:#5E7479;margin-bottom:18px}}
.card{{background:#fff;border:1px solid #D7E3E0;border-radius:12px;padding:16px 18px;margin:14px 0}}
.chip{{display:inline-block;background:#E6F3F1;color:#0B5F5A;border-radius:999px;padding:4px 10px;margin:3px 8px 3px 0;font-size:13px}}
table{{border-collapse:collapse;width:100%;font-size:13px}} th,td{{border-bottom:1px solid #D7E3E0;padding:8px 10px;text-align:left;vertical-align:top;word-break:break-word}}
th{{background:#EAF3F1;color:#0B5A56}} td{{font-size:12.5px}} .foot{{color:#5E7479;font-size:12px;margin-top:18px}}
</style></head><body>
<h1>{e(title)}</h1><div class="meta">{e(generated)}</div>
<div class="card"><h2>{e(tr('report_summary'))}</h2>{summary_html}</div>
<div class="card"><table><thead><tr>{''.join(f'<th>{e(label)}</th>' for label in (tr('report_col_date'),tr('report_col_item'),tr('report_col_action'),tr('report_col_status'),tr('report_col_duration'),tr('report_col_code'),tr('report_col_source'),tr('report_col_hash'),tr('report_col_message')))}</tr></thead><tbody>{rows_html}</tbody></table></div>
<div class="foot">{e(tr('report_footer'))}</div>
</body></html>'''

def latest_release(repo='Miguel156/Automate-Installation-Center',timeout=8):
    request=urllib.request.Request(
        f'https://api.github.com/repos/{repo}/releases/latest',
        headers={'Accept':'application/vnd.github+json','User-Agent':'CentralInstalacao'},
    )
    with urllib.request.urlopen(request,timeout=timeout) as response:
        return json.loads(response.read().decode('utf-8'))

def parse_version(value):
    return tuple(int(part) for part in re.findall(r'\d+',str(value or ''))[:3])

def is_newer(latest,current):
    return parse_version(latest)>parse_version(current)
