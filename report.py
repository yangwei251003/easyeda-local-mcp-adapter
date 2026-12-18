"""Read only /health on the same local ports as Bridge.discover."""
from server import Bridge


def report(bridge):
    found, timeouts = bridge.survey()
    known = [p for p, _ in found]
    groups = [('已识别', known), ('超时', timeouts),
              ('未确认', [p for p in bridge.ports if p not in known + timeouts])]
    rows = ''.join(f'<h2>{name} · {len(ports)}</h2><p>' +
                   (' / '.join(str(int(p)) for p in ports) or '—') + '</p>' for name, ports in groups)
    return ('<!doctype html><html lang="zh-CN"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Bridge · 本机快照</title><style>body{font:18px/1.7 system-ui;'
            'color:#18384c;margin:6vh auto;max-width:620px;padding:20px}h2{border-top:1px solid #abc}</style>'
            '<h1>Bridge 端口快照</h1>超时需复核，未确认含非目标响应和连接失败。'
            '仅为服务标识，不证明工程或窗口可用。' + rows + '</html>')


if __name__ == '__main__':
    from pathlib import Path
    with Path('bridge-status.html').open('x', encoding='utf-8') as stream:
        stream.write(report(Bridge()))
