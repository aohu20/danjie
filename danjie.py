import os, sys, json, math, random, time, re, subprocess, threading, tempfile, wave, struct
import base64, binascii, datetime
import urllib.request
import tkinter as tk

W, H = 1200, 700
HUD = 96
CY = HUD + (H - HUD) // 2
WORLD_W, WORLD_H = 3200, 2400
BAG_CAP = 100
PILL_CAP = 300000
MAP_VIEW = 1600
FROZEN = bool(getattr(sys, 'frozen', False))
BASE = os.path.dirname(os.path.abspath(sys.executable if FROZEN else __file__))
SHOT_PATH = os.path.join(BASE, 'shot_tk.png')
VER = 'V2.108'
UPDATE_URL = 'https://github.com/aohu20/danjie/releases/latest/download/update.json'
UPDATE_URL_ALT = 'https://ghfast.top/https://github.com/aohu20/danjie/releases/latest/download/update.json'
UPDATE_URL_ALT3 = 'https://gh-proxy.com/https://github.com/aohu20/danjie/releases/latest/download/update.json'
UPDATE_URL_ALT2 = 'https://ntfy.sh/danjie_v/json?poll=1&since=all'
MIRRORS = ['https://github.com/aohu20/danjie/releases/latest/download/danjie.py',
           'https://ghfast.top/https://github.com/aohu20/danjie/releases/latest/download/danjie.py',
           'https://gh-proxy.com/https://github.com/aohu20/danjie/releases/latest/download/danjie.py']
DEFAULT_BIND = {'pickup':'f','bag':'e','map':'g','info':'k','eatall':'q','eatq':'z','idle':'h','folio':'l','task':'j','char':'o','appr':'y','eq':'t','season':'n','stat':'x','pet':'p','dg':'c','tw':'v','pillf':'r'}
BIND_LABEL = {'pickup': '\u62fe\u53d6', 'bag': '\u80cc\u5305', 'map': '\u4e39\u56fe', 'info': '\u5730\u56fe\u8be6\u60c5', 'eatall': '\u4e00\u952e\u670d\u4e39', 'eatq': '\u5feb\u6377\u670d\u4e39', 'idle': '\u6302\u673a', 'folio': '\u5996\u8c31', 'task': '\u60ac\u8d4f', 'char': '\u89d2\u8272', 'appr': '\u9274\u5b9a', 'eq': '\u88c5\u5907', 'season': '\u8d5b\u5b63', 'stat': '\u6218\u7ee9', 'pet': '\u7075\u5ba0', 'dg': '\u6d1e\u5929', 'tw': '\u901a\u5929\u5854', 'pillf': "\u4e39\u836f\u56fe\u9274"}
HDR = {'User-Agent': 'curl/8.0', 'Accept': '*/*'}
SAVE_PATH = os.path.join(BASE, 'danjie_save.json')
CLOUD_SAVE = 'https://ntfy.sh/'
WORLD_URL = 'https://ntfy.sh/danjie_world'
RANK_URL = 'https://ntfy.sh/danjie_rank'
PLAY_URL = 'https://ntfy.sh/danjie_play'
CHAT_URL = 'https://ntfy.sh/danjie_chat'
PVP_URL = 'https://ntfy.sh/danjie_pvp'
GUEST_URL = 'https://cdn.jsdelivr.net/gh/aohu20/danjie@main/world.json'
DEFAULT_GUEST = {'id': 'cloudhost1', 'x': 1900, 'y': 1000, 'm': 0, 'hp': 100, 'mx': 104, 'k': 'guest', 'n': 'CloudHost'}
AI_DEFS = [("\u5251\u75f4\u00b7\u65e0\u6daf", '#d86a5a', 6.0e9), ("\u7434\u9b54\u00b7\u758f\u5f71", '#a07ae8', 6.0e17),
           ("\u5200\u72c2\u00b7\u65ad\u5cb3", '#e0a04a', 6.0e21)]
BGM_PATH = os.path.join(tempfile.gettempdir(), 'danjie_bgm0.wav')
BGM_TRACKS = [os.path.join(tempfile.gettempdir(), 'danjie_bgm%d.wav' % i) for i in range(3)]
SFX_PATH = os.path.join(tempfile.gettempdir(), 'danjie_sfx_%s.wav')

CHANGELOG = [('V2.108', '\u4fee\u590d\u8d5b\u5b63\u6210\u5c31\u4e0e\u7075\u5149\u89e3\u9501\u5956\u52b1\u672a\u5373\u65f6\u5b58\u6863\uff1b\u88c5\u5907\u5957\u88c5\u52a0\u6210\u5e76\u5165\u5355\u6b21\u5c5e\u6027\u8ba1\u7b97\uff1b\u6218\u7ee9\u65b0\u589e\u79d8\u5883\u901a\u5173\u6b21\u6570\uff1b\u540c\u6b65 HTML/APK\u3002'),
             ('V2.107', '\u4fee\u590d\u6210\u5c31\u3001\u4efb\u52a1\u3001\u65e5\u5e38\u5956\u52b1\u8fbe\u6210\u540e\u672a\u5373\u65f6\u5b58\u6863\uff1b\u7075\u5ba0\u5c5e\u6027\u6539\u7528\u67e5\u8868\u51cf\u5c11\u91cd\u590d\u904d\u5386\uff1b\u6218\u7ee9\u65b0\u589e\u7075\u5ba0\u6700\u9ad8\u7b49\u7ea7\uff1b\u540c\u6b65 HTML/APK\u3002'),
    ('V2.106', '\u4fee\u590d\u7194\u4e39\u3001\u5206\u89e3\u3001\u9500\u6bc1\u88c5\u5907\u540e\u672a\u7acb\u5373\u5b58\u6863\uff1b\u79fb\u9664\u542f\u52a8\u65f6\u91cd\u590d\u5c5e\u6027\u5237\u65b0\uff1b\u6218\u7ee9\u65b0\u589e\u7075\u5ba0\u6536\u5f55\u4e0e\u51fa\u6218\u663e\u793a\uff1b\u540c\u6b65 HTML/APK\u3002'),
    ('V2.105', '\u4fee\u590d\u7075\u5ba0\u62a4\u4f53\u51cf\u4f24\u672a\u751f\u6548\uff1b\u8f6e\u56de\u540e\u6e05\u7406\u6b8b\u7559\u4e34\u65f6\u589e\u76ca\uff1b\u6218\u7ee9\u65b0\u589e\u8fde\u65a9\u589e\u76ca\uff1b\u5c5e\u6027\u5237\u65b0\u53bb\u91cd\uff1b\u540c\u6b65 HTML/APK\u3002'),
    ('V2.104', '\u4fee\u590d\u6700\u9ad8\u8fde\u65a9\u672a\u5199\u5165\u5b58\u6863\u3001\u91cd\u5f00\u6e05\u96f6\uff1b\u6218\u7ee9\u65b0\u589e\u4e94\u8fde\u65a9\u573a\u6b21\uff1b\u8fde\u65a9\u7a81\u7834\u4e94\u8fde\u65f6\u8ba1\u6570\uff1b\u5c5e\u6027\u5237\u65b0\u53bb\u91cd\uff1b\u540c\u6b65 HTML/APK\u3002'),
    ('V2.103', '\u4fee\u590d\u624b\u52a8\u6dec\u4f53\u3001\u609f\u9053\u3001\u5996\u8c31\u6210\u5c31\u3001\u4e39\u836f\u6210\u957f\u4e0e\u8d5b\u5b63\u52a0\u6210\u540e\u5c5e\u6027\u5feb\u7167\u672a\u540c\u6b65\u6700\u5927\u751f\u547d\uff1b\u6218\u7ee9\u65b0\u589e\u6700\u9ad8\u8fde\u65a9\uff1b\u89d2\u8272\u9762\u677f\u663e\u793a\u672a\u9274\u5b9a\u88c5\u5907\u6570\uff1b\u5c5e\u6027\u5237\u65b0\u590d\u7528\u7edf\u4e00\u5feb\u7167\uff1bHTML/APK \u540c\u6b65 V2.103\u3002'),
    ('V2.102', '\u4fee\u590d\u6302\u673a\u6210\u957f\u4e0e\u66b4\u51fb\u7ed3\u675f\u540e\u5c5e\u6027\u5feb\u7167\u5237\u65b0\u65f6\u6700\u5927\u751f\u547d\u672a\u540c\u6b65\uff1b\u89d2\u8272\u9762\u677f\u663e\u793a\u884c\u56ca\u4e0e\u88c5\u5907\u69fd\u5360\u7528\uff1b\u5c5e\u6027\u5237\u65b0\u5408\u5e76\u4e3a\u7edf\u4e00\u5feb\u7167\u65b9\u6cd5\uff1bHTML/APK \u540c\u6b65 V2.102\u3002'),
    ('V2.101', '\u52a0\u8f7d\u5b58\u6863\u65f6\u5c06\u4e2d\u6bd2\u503c\u4e0e\u4e39\u836f\u6570\u91cf\u9650\u5236\u5728\u5408\u6cd5\u4e0a\u9650\u5185\uff0c\u4fee\u590d\u88c5\u5907\u4f4d\u7f6e\u9519\u4f4d\u56de\u6536\uff1b\u5c5e\u6027\u5feb\u7167\u9694\u5e27\u590d\u7528\uff0c\u51cf\u5c11\u91cd\u590d\u8ba1\u7b97\uff1b\u89d2\u8272\u9762\u677f\u663e\u793a\u4e39\u836f\u5e93\u5b58\u4e0e\u4e0a\u9650\uff1bHTML/APK \u540c\u6b65 V2.101\u3002'),
    ('V2.100', '\u635f\u574f\u88c5\u5907\u4e2d\u7684 NaN/Inf \u66b4\u51fb\u3001\u5438\u8840\u3001\u589e\u4f24\u6539\u4e3a\u62d2\u7edd\u5e76\u56de\u9000 0\uff1b\u7075\u5ba0\u9762\u677f\u663e\u793a\u603b\u7b49\u7ea7\uff1bHTML/APK \u540c\u6b65 V2.100\u3002'),
    ('V2.99', '\u635f\u574f\u5b58\u6863\u4e2d\u7684 NaN/Inf \u6d6e\u70b9\u503c\u6539\u4e3a\u62d2\u7edd\u5e76\u56de\u9000\u9ed8\u8ba4\uff0c\u907f\u514d\u6302\u673a\u65f6\u957f\u7b49\u7edf\u8ba1\u9762\u677f\u5f02\u5e38\uff1b\u5996\u8c31\u4e0b\u4e00\u6863\u5956\u52b1\u663e\u793a\u4e39\u5143\uff1bHTML/APK \u540c\u6b65 V2.99\u3002'),
    ('V2.98', '\u635f\u574f\u5b58\u6863\u4e2d\u7684\u975e\u6570\u503c\u6210\u957f\u3001\u8d5b\u5b63\u4e0e\u8ba1\u65f6\u5b57\u6bb5\u6539\u4e3a\u5b89\u5168\u89e3\u6790\uff0c\u907f\u514d\u975e\u6cd5\u503c\u4e2d\u65ad\u540e\u7eed\u6062\u590d\uff1b\u4e39\u836f\u56fe\u9274\u65b0\u589e\u5df2\u670d\u4e39\u836f\u603b\u6570\uff1bHTML/APK \u540c\u6b65 V2.98\u3002'),
           ('V2.97', '\u6e05\u6d17\u635f\u574f\u5b58\u6863\u4e2d\u7684\u4e39\u836f\u3001\u7075\u5ba0\u3001\u56fe\u9274\u4e0e\u88c5\u5907\u5b57\u6bb5\uff0c\u5ffd\u7565\u975e\u6cd5\u6570\u503c\u548c\u975e\u5217\u8868\u8bb0\u5f55\uff0c\u907f\u514d\u574f\u5b58\u6863\u4e2d\u65ad\u540e\u7eed\u6062\u590d\uff1b\u5996\u8c31\u9762\u677f\u65b0\u589e\u7d2f\u8ba1\u65a9\u5996\u603b\u6570\uff1bHTML/APK \u540c\u6b65 V2.97\u3002'),
           ('V2.96', '\u6e05\u6d17\u6d3b\u52a8\u5956\u52b1\u8bb0\u5f55\u7c7b\u578b\u5e76\u5ffd\u7565\u65e0\u6548\u5730\u56fe\u51fb\u6740/\u89e3\u9501\u7d22\u5f15\uff0c\u907f\u514d\u574f\u5b58\u6863\u89e6\u53d1\u52a0\u8f7d\u4e2d\u65ad\uff1b\u4fee\u590d\u8d5b\u5b63\u6210\u5c31\u8fbe\u6210\u540e\u672a\u9886\u7edf\u8ba1\u6ede\u540e\uff1b\u8d5b\u5b63\u9762\u677f\u663e\u793a\u5f85\u9886\u6210\u5c31\u6570\uff1bHTML/APK \u540c\u6b65 V2.96\u3002'),
           ('V2.95', '\u6e05\u7406\u91cd\u590d/\u8d8a\u754c\u7684\u8d5b\u5b63\u6210\u5c31\u9886\u53d6\u8bb0\u5f55\uff0c\u4fee\u590d\u672a\u9886\u7edf\u8ba1\u4e0e\u8fdb\u5ea6\u504f\u5dee\uff1b\u6218\u7ee9\u9762\u677f\u65b0\u589e\u8d5b\u5b63\u6210\u5c31\u5b8c\u6210\u6570\uff1bHTML/APK \u540c\u6b65 V2.95\u3002'),
           ('V2.94', '\u4fee\u590d\u65e7\u5b58\u6863\u7f3a\u5c11\u8d5b\u5b63\u79d8\u5883/\u5854\u65b0\u8ba1\u6570\u5b57\u6bb5\u65f6\u65e7\u8fdb\u5ea6\u88ab\u6e05\u96f6\uff1b\u6218\u7ee9\u9762\u677f\u65b0\u589e\u8d5b\u5b63\u672a\u9886\u6210\u5c31\u7edf\u8ba1\uff1bHTML/APK \u540c\u6b65 V2.94\u3002'),
           ('V2.93', '\u4FEE\u590D\u8D5B\u5B63\u4E09\u500D\u500D\u7387\u6210\u5C31\u6070\u597D\u4E09\u500D\u65F6\u672A\u8FBE\u6210\uFF1B\u8D5B\u5B63\u9762\u677F\u663E\u793A\u6700\u63A5\u8FD1\u672A\u9886\u53D6\u6210\u5C31\u8FDB\u5EA6\uFF1BHTML/APK \u540C\u6B65 V2.93\u3002'),
           ('V2.92', '\u4fee\u590d\u5b58\u6863\u540e\u8d5b\u5b63\u79d8\u5883\u4e0e\u5854\u6210\u5c31\u8fdb\u5ea6\u6cbf\u7528\u65e7\u5feb\u7167\uff1b\u8d5b\u5b63\u9762\u677f\u663e\u793a\u6210\u5c31\u5df2\u9886\u8fdb\u5ea6\uff1bHTML/APK \u540c\u6b65 V2.92\u3002'),
           ('V2.91', '\u4fee\u590d\u8d5b\u5b63\u5854\u6210\u5c31\u6cbf\u7528\u6c38\u4e45\u5854\u8fdb\u5ea6\u5bfc\u81f4\u8de8\u8d5b\u5b63\u91cd\u590d\u8fbe\u6210\uff1b\u65b0\u589e\u767b\u5854\u6b21\u6570\u7d2f\u8ba1\u7edf\u8ba1\uff1bHTML/APK \u540c\u6b65 V2.91\u3002'),
           ('V2.90', '\u4fee\u590d\u8d5b\u5b63\u500d\u7387\u6210\u5c31\u6cbf\u7528\u6c38\u4e45\u500d\u7387\u5bfc\u81f4\u8de8\u8d5b\u5b63\u91cd\u590d\u8fbe\u6210\uff1b\u65b0\u589e\u6210\u5c31\u7d2f\u8ba1\u7edf\u8ba1\uff1bHTML/APK \u540c\u6b65 V2.90\u3002'),
           ('V2.89', '\u4fee\u590d\u8d5b\u5b63\u6d1e\u5929\u6210\u5c31\u6cbf\u7528\u6c38\u4e45\u901a\u5173\u6b21\u6570\u5bfc\u81f4\u8de8\u8d5b\u5b63\u91cd\u590d\u8fbe\u6210\uff1b\u65b0\u589e\u7075\u5149\u52a9\u6218\u65a9\u5996\u7d2f\u8ba1\u7edf\u8ba1\uff1bHTML/APK \u540c\u6b65 V2.89\u3002'),
           ('V2.88', '\u4fee\u590d\u8d5b\u5b63\u7075\u5149\u6210\u5c31\u6cbf\u7528\u6c38\u4e45\u89e3\u9501\u6807\u8bb0\u5bfc\u81f4\u8de8\u8d5b\u5b63\u91cd\u590d\u8fbe\u6210\uff1b\u65b0\u589e\u7075\u5149\u5f00\u542f\u6b21\u6570\u7d2f\u8ba1\u7edf\u8ba1\uff1bHTML/APK \u540c\u6b65 V2.88\u3002'),

                ('V2.87', '\u4fee\u590d\u6302\u673a\u65f6\u957f\u88ab\u4e39\u5143\u6536\u76ca\u8ba1\u65f6\u8986\u76d6\u4e14\u6302\u673a\u6536\u76ca\u672a\u5b58\u6863\uff1b\u65b0\u589e\u6302\u673a\u4e39\u5143\u4e0e\u4e39\u836f\u7d2f\u8ba1\u7edf\u8ba1\uff1bHTML/APK \u540c\u6b65 V2.87\u3002'),

                ('V2.86', '\u4fee\u590d\u8d5b\u5b63\u500d\u7387\u4e39\u6210\u5c31\u8de8\u8d5b\u5b63\u7528\u7d2f\u8ba1\u6b21\u6570\uff1b\u65b0\u589e PVP \u6700\u9ad8\u8fde\u80dc\u8bb0\u5f55\u5e76\u5728\u6218\u7ee9\u9762\u677f\u5c55\u793a\uff1bHTML/APK \u540c\u6b65 V2.86\u3002'),

                ('V2.85', '\u4fee\u590d\u8d5b\u5b63\u91cd\u7f6e\u672a\u6e05\u96f6\u672c\u5b63\u62bd\u5956\u6b21\u6570\uff0c\u907f\u514d\u8d5b\u5b63\u6210\u5c31\u8de8\u8d5b\u5b63\u7d2f\u8ba1\uff1b\u65b0\u589e PVP \u8fde\u80dc\u8ba1\u6570\u5e76\u5728\u6218\u7ee9\u9762\u677f\u5c55\u793a\uff1bHTML/APK \u540c\u6b65 V2.85\u3002'),

                ('V2.84', '\u6253\u5305\u4fee\u590d\uff1aPyInstaller frozen \u6a21\u5f0f\u4e0b\u5b58\u6863\u653e\u5230 EXE \u540c\u76ee\u5f55\u3001\u91cd\u542f\u76f4\u63a5\u542f\u52a8 EXE\u3001\u4e0d\u518d\u8986\u76d6\u4e34\u65f6\u6e90\u7801\uff1bRelease \u65b0\u589e Windows EXE \u4e0b\u8f7d\uff1bHTML/APK \u540c\u6b65 V2.84\u3002'),

                ('V2.83', '\u8865\u4e01\uff1a\u4fee\u590d\u51fb\u5012\u5bf9\u624b\u4f46\u5bf9\u65b9\u65e0\u4e39\u53ef\u7206\u65f6\u4e0d\u8ba1 PVP \u51fb\u6740\u4e0e\u8d5b\u5b63\u6597\u6cd5\u6210\u5c31\u8fdb\u5ea6\uff1b\u6218\u7ee9\u9762\u677f\u8865\u5165 PVP \u51fb\u6740\u3001\u9635\u4ea1\u4e0e\u80dc\u7387\uff1bHTML/APK \u540c\u6b65\u7248\u672c\u3002'),

                ("V2.82", "\u8865\u4e01\uff1a\u4fee\u590d PVP \u51fb\u6740\u4e0e\u88ab\u51fb\u5012\u6b21\u6570\u672a\u5b58\u6863\u3001\u8d5b\u5b63\u5f00\u542f/\u4e0a\u699c\u6807\u8bb0\u672a\u968f\u8d5b\u5b63\u6e05\u96f6\uff1bPVP \u80dc\u8d1f\u4e0e\u7206\u4e39\u540e\u7acb\u5373\u5b58\u6863\uff1b\u6218\u7ee9\u65b0\u589e PVP \u51fb\u6740\u7edf\u8ba1\uff1bHTML/APK \u540c\u6b65\u7248\u672c\u3002"),
                ("V2.81", "\u8865\u4e01\uff1a\u4fee\u590d\u7075\u5149\u52a9\u6218\u4e0e\u672c\u5b63\u670d\u4e39\u8ba1\u6570\u672a\u968f\u5b58\u6863\u4fdd\u7559\uff0c\u8d5b\u5b63\u5207\u6362\u672a\u6e05\u96f6\uff1b\u7075\u5149\u5f00\u542f\u671f\u95f4\u65a9\u5996\u8ba1\u5165\u7075\u5149\u6218\u7ee9\uff1b\u89d2\u8272\u9762\u677f\u65b0\u589e\u7075\u5149\u52a9\u6218\u4e0e\u672c\u5b63\u670d\u4e39\u7edf\u8ba1\uff1bHTML/APK \u540c\u6b65\u7248\u672c\u3002"),
                ("V2.80", "\u8865\u4e01\uff1a\u4fee\u590d\u4e39\u5143\u62bd\u5956\u6b21\u6570\u672a\u968f\u5b58\u6863\u4fdd\u7559\uff0c\u6d3b\u52a8\u53c2\u4e0e\u540e\u7acb\u5373\u5b58\u6863\uff1b\u6218\u7ee9\u65b0\u589e\u62bd\u5956\u4e0e\u6d3b\u52a8\u53c2\u4e0e\u6b21\u6570\u7edf\u8ba1\u3002"),
                ("V2.79", "\u8865\u4e01\uff1a\u4fee\u590d\u80cc\u5305\u6392\u5e8f\u540e\u672a\u7acb\u5373\u5b58\u6863\uff1b\u88c5\u5907\u8be6\u60c5\u8865\u5145\u57fa\u7840\u8bc4\u5206\u4e0e\u8bcd\u6761\u8bc4\u5206\u62c6\u5206\u9884\u89c8\uff0c\u5e76\u540c\u6b65\u5347\u9636\u653b\u9632\u8840\u6298\u7b97\u3002"),
                ("V2.78", "\u8865\u4e01\uff1a\u4fee\u590d\u7a7f\u6234\u88c5\u5907\u672a\u7acb\u5373\u5b58\u6863\uff1b\u88c5\u5907\u9762\u677f\u8865\u5145\u4e0b\u4e00\u9636\u4e39\u5143\u3001\u805a\u6c14\u4e39\u4e0e\u51dd\u5143\u4e39\u9884\u89c8\uff0c\u5347\u9636\u6761\u4ef6\u66f4\u76f4\u89c2\u3002"),
                ("V2.77", "\u8865\u4e01\uff1a\u4e0b\u7ebf\u5b98\u7f51\u5e76\u79fb\u9664\u6e38\u620f\u5185\u5b98\u7f51\u6309\u94ae\u3001\u94fe\u63a5\u4e0e\u5b98\u7f51\u4e0b\u8f7d\u63d0\u793a\uff1b\u4e0b\u8f7d\u4e0e\u66f4\u65b0\u5165\u53e3\u4ee5 GitHub Release\u3001ntfy \u6e05\u5355\u548c\u955c\u50cf\u4e3a\u51c6\u3002"),
                ("V2.76", "\u65b0\u589e\u88c5\u5907\u5347\u9636\uff1a\u53f3\u952e\u88c5\u5907\u884c\u6d88\u8017\u805a\u6c14\u4e39\u3001\u51dd\u5143\u4e39\u4e0e\u4e39\u5143\u63d0\u5347\u9636\u6570\uff0c\u4fdd\u7559\u5f3a\u5316\u7b49\u7ea7\uff1b\u57fa\u7840\u653b\u9632\u8840\u4e0e\u7279\u6b8a\u8bcd\u6761\u83b7\u5f97\u72ec\u7acb\u6210\u957f\uff0c\u65e7\u6863\u9636\u6570\u9ed8\u8ba4\u4e3a\u96f6\u5e76\u517c\u5bb9\uff1bHTML/APK \u540c\u6b65\u7248\u672c\u3002"),
                ("V2.75", "\u4fee\u590d\u7075\u5ba0\u51fa\u6218\u3001\u5347\u7ea7\u4e0e\u6536\u670d\u540e\u5c5e\u6027\u548c\u6c14\u8840\u4e0a\u9650\u672a\u5373\u65f6\u5237\u65b0\uff0c\u4e14\u7075\u5ba0\u53d8\u5316\u672a\u7acb\u5373\u5b58\u6863\uff1b\u6218\u7ee9\u65b0\u589e\u7075\u5ba0\u517b\u6210\u6b21\u6570\u5e76\u968f\u5b58\u6863\u4fdd\u7559\uff1bHTML/APK \u540c\u6b65\u7248\u672c\u3002"),
                ("V2.74", "\u4fee\u590d\u5355\u4ef6\u9274\u5b9a\u4e0e\u4e00\u952e\u9274\u5b9a\u540e\u672a\u7acb\u5373\u5b58\u6863\u7684\u95ee\u9898\uff1b\u6218\u7ee9\u65b0\u589e\u5b9d\u5149\u5347\u9636\u6b21\u6570\u5e76\u968f\u5b58\u6863\u4fdd\u7559\uff1b\u9274\u5b9a\u54c1\u8d28\u5347\u9636\u5355\u72ec\u8ba1\u6570\uff1bHTML/APK \u540c\u6b65\u7248\u672c\u3002"),
                ("V2.73", "\u4fee\u590d\u9274\u5b9a\u53f0\u9009\u4e2d\u672a\u9274\u5b9a\u88c5\u5907\u4ecd\u663e\u793a\u8bc4\u5206\u4e0e\u8bc4\u8bed\u7684\u95ee\u9898\uff1b\u672a\u9274\u5b9a\u8bcd\u6761\u533a\u6539\u4e3a\u5f85\u9274\u5b9a\u63d0\u793a\uff1b\u80cc\u5305\u4e0e\u9274\u5b9a\u53f0\u6807\u9898\u663e\u793a\u672a\u9274\u5b9a\u6570\u91cf\uff1b\u80cc\u5305\u5bf9\u6bd4\u7f13\u5b58\u5f53\u524d\u88c5\u5907\u8bc4\u5206\u4ee5\u51cf\u5c11\u91cd\u590d\u8ba1\u5206\uff1bHTML/APK \u540c\u6b65\u7248\u672c\u3002"),
                ("V2.72", "\u4fee\u590d\u7f3a\u5c11\u9274\u5b9a\u6807\u5fd7\u7684\u88c5\u5907\u5728\u9274\u5b9a\u53f0\u3001\u80cc\u5305\u8be6\u60c5\u3001\u4f69\u6234\u3001\u4e00\u952e\u9274\u5b9a\u3001\u5408\u6210\u4e0e\u62fe\u53d6\u4e2d\u4ecd\u6309\u5df2\u9274\u5b9a\u5904\u7406\uff1b\u672a\u9274\u5b9a\u88c5\u5907\u8be6\u60c5\u65b0\u589e\u57fa\u7840\u5c5e\u6027\u9884\u89c8\u5e76\u9690\u85cf\u8bcd\u6761\u4e0e\u8bc4\u5206\uff1b\u88c5\u5907\u5bf9\u8c61\u8865\u9f50\u8bcd\u6761\u9636\u6570\u548c\u6570\u503c\u5b57\u6bb5\uff1bHUD \u6218\u529b\u7ed3\u679c\u590d\u7528\u4e00\u6b21\u8ba1\u7b97\uff1bHTML \u540c\u6b65\u9884\u89c8\u4e0e\u7248\u672c\u3002"),
                ("V2.71", "\u4fee\u590d\u65e7\u6863\u88c5\u5907\u7f3a\u5c11\u9274\u5b9a\u6807\u5fd7\u65f6\u88ab\u8bef\u8ba4\u4e3a\u5df2\u9274\u5b9a\uff1b\u65b0\u589e\u9274\u5b9d\u4e94\u5341\u4ef6\u6c38\u4e45\u6210\u5c31\uff1b\u6d3b\u52a8\u5143\u6570\u636e\u7f13\u5b58\uff0c\u51cf\u5c11\u9762\u677f\u5237\u65b0\u65f6\u7684\u91cd\u590d\u5206\u914d\u3002"),
                ("V2.70", "\u6d3b\u52a8\u53c2\u4e0e\u6b21\u6570\u8ba1\u5165\u6c38\u4e45\u6210\u5c31\uff1a\u6d3b\u52a8\u4e09\u5341\u6b21\u5956\u4e39\u5143\uff0c\u6d3b\u52a8\u767e\u6b21\u5956\u500d\u7387\u4e39\uff1b\u4fee\u590d\u5366\u8c61\u7075\u5ba0\u7b49\u7ea7\u53ef\u80fd\u8d85\u8fc7\u4e8c\u5341\u7ea7\uff1b\u6d3b\u52a8\u6700\u8fd1\u7ed3\u679c\u5199\u5165\u5b58\u6863\u5e76\u8de8\u56de\u5408\u4fdd\u7559\u3002"),
                ("V2.69", "\u6d3b\u52a8\u5361\u7247\u70b9\u51fb\u5c55\u5f00\u4e3a\u72ec\u7acb\u8be6\u60c5\u65b9\u6846\uff1b\u6d3b\u52a8\u6269\u5c55\u4e3a\u4e39\u836f\u3001\u5b9d\u5668\u3001\u7075\u5ba0\u3001\u5386\u7ec3\u3001\u4e39\u5143\u3001\u526f\u672c\u3001\u6dec\u4f53\u3001\u5bfb\u5b9d\u3001\u6210\u957f\u3001\u7075\u517d\u3001\u6cd5\u5b9d\u3001\u4e39\u65b9\u3001\u5366\u8c61\u517113\u9879\uff1b\u65b0\u589e\u6d3b\u52a8\u5956\u52b1\u4e0e\u5386\u53f2\u8bb0\u5f55\uff1bHTML/APK \u540c\u6b65\u6d3b\u52a8\u8be6\u60c5\u4ea4\u4e92\u3002"),
                ("V2.68", "\u4fee\u590d\u6d3b\u52a8\u5b9d\u5668\u9601\u88c5\u5907\u88ab\u76f4\u63a5\u6807\u8bb0\u5df2\u9274\u5b9a\u4e14\u65e0\u8bcd\u6761\uff1a\u6539\u4e3a\u672a\u9274\u5b9a\u5165\u5305\uff0c\u9274\u5b9a\u540e\u968f\u673a\u751f\u6210\u8bcd\u6761\uff1b\u80cc\u5305\u8be6\u60c5\u663e\u793a\u672a\u9274\u5b9a\u88c5\u5907\u9884\u8ba1\u9274\u5b9a\u8d39\u7528\uff1b\u65b0\u589e\u6d3b\u52a8\u9762\u677f --lot \u56de\u5f52\u622a\u56fe\uff1bHTML \u540c\u6b65\u6d3b\u52a8\u88c5\u5907\u9274\u5b9a\u72b6\u6001\u3002"),
                ("V2.67", "\u80cc\u5305\u5217\u8868\u4e0d\u518d\u5185\u8054\u653b\u9632\u8840\u7b49\u5c5e\u6027\uff0c\u70b9\u51fb\u88c5\u5907\u5f39\u51fa\u72ec\u7acb\u8be6\u60c5\u6846\u5e76\u53ef\u5728\u8be6\u60c5\u4e2d\u4f69\u6234\uff1b\u672a\u9274\u5b9a\u88c5\u5907\u8be6\u60c5\u4ec5\u663e\u793a\u72b6\u6001\uff1b\u4fee\u590d\u6362\u88c5\u6216\u6392\u5e8f\u540e\u80cc\u5305\u8be6\u60c5\u7d22\u5f15\u672a\u6e05\u7a7a\uff1bHTML \u540c\u6b65\u80cc\u5305\u8be6\u60c5\u4ea4\u4e92\u3002"),
                ("V2.66", "\u4fee\u590d\u5f3a\u5316\u540e\u6c14\u8840\u4e0a\u9650\u672a\u5237\u65b0\u3001\u5f3a\u5316\u7ed3\u679c\u672a\u5b58\u6863\uff0c\u4ee5\u53ca\u88c5\u5907\u9762\u677f\u4ecd\u6309 +15 \u663e\u793a\u5f3a\u5316\u4e0a\u9650\uff1b\u88c5\u5907\u9762\u677f\u6c47\u603b\u5168\u8eab\u5f3a\u5316\u7b49\u7ea7\u4e0e\u5269\u4f59\u5f3a\u5316\u8fdb\u5ea6\uff1bHTML \u7075\u5ba0\u52a0\u6210\u6539\u4e3a\u6309\u4e3b\u7ebf\u4f5c\u7528\u4e8e\u6700\u7ec8\u653b\u9632\u8840\u3002"),
                ("V2.65", "\u4fee\u590d\u4e00\u952e\u5378\u4e0b\u3001\u4e00\u952e\u7a7f\u642d\u4e0e\u62fe\u53d6\u6362\u88c5\u540e\u9274\u5b9a\u3001\u5408\u6210\u9762\u677f\u65e7\u9009\u62e9\u672a\u6e05\u7a7a\uff1b\u88c5\u5907\u9762\u677f\u663e\u793a\u540c\u54c1\u8d28\u5957\u88c5\u4ef6\u6570\u3001\u5f53\u524d\u52a0\u6210\u4e0e\u4e0b\u4e00\u6863\u8fdb\u5ea6\uff1b\u9762\u677f\u72b6\u6001\u968f\u88c5\u5907\u53d8\u5316\u7edf\u4e00\u91cd\u7f6e\u5237\u65b0\u3002"),
                ("V2.64", "\u4fee\u590d\u7a7f\u6234\u3001\u5206\u89e3\u3001\u9500\u6bc1\u3001\u5408\u6210\u4e0e\u81ea\u52a8\u7a7f\u6234\u540e\u9762\u677f\u65e7\u7d22\u5f15\u548c\u5c5e\u6027\u672a\u5237\u65b0\uff1b\u8bc4\u5206\u7f13\u5b58\u5957\u88c5\u52a0\u6210\u51cf\u5c11\u91cd\u590d\u8ba1\u7b97\uff1b\u65b0\u589e\u8bc4\u5206\u6784\u6210\u4e0e\u540c\u90e8\u4f4d\u8bc4\u5206\u5dee\uff0cHTML \u540c\u6b65\u5957\u88c5\u8bc4\u5206\u4e0e\u5408\u6210\u6570\u503c\u3002"),
                ("V2.63", "\u4fee\u590d\u80cc\u5305\u6392\u5e8f\u540e\u9274\u5b9a\u7ed3\u679c\u4e0e\u5408\u6210\u9009\u62e9\u4ecd\u5f15\u7528\u65e7\u7d22\u5f15\uff1b\u5408\u6210\u6750\u6599\u7d22\u5f15\u6309\u5347\u5e8f\u79fb\u9664\uff0c\u907f\u514d\u8bef\u5220\uff1b\u80cc\u5305\u5df2\u9274\u5b9a\u88c5\u5907\u663e\u793a\u4e0e\u5f53\u524d\u7a7f\u6234\u5bf9\u6bd4\u7684\u80dc/\u900a/\u5e73/\u7a7a\u89d2\u6807\u3002"),
                ("V2.62", "\u672a\u9274\u5b9a\u88c5\u5907\u53ea\u80fd\u664b\u54c1\u5408\u6210\uff0c\u5df2\u9274\u5b9a\u88c5\u5907\u53ea\u80fd\u8bcd\u6761\u5408\u6210\uff1b\u664b\u54c1\u7ed3\u679c\u6e05\u7a7a\u8bcd\u6761\uff0c\u8bcd\u6761\u5408\u6210\u4fdd\u7559\u5df2\u9274\u5b9a\u72b6\u6001\uff1b\u9274\u5b9a\u7ed3\u679c\u8bcd\u6761\u5355\u72ec\u6210\u6846\uff0c\u5e76\u6e05\u7406\u65e7\u5b58\u6863\u65e0\u6548\u8bcd\u6761\u9519\u4f4d\u3002"),
                ("V2.61", "\u6062\u590d\u4e00\u952e\u9274\u5b9a\uff1b\u6279\u91cf\u9274\u5b9a\u540e\u53ea\u5f39\u51fa\u603b\u7ed3\uff0c\u6c47\u603b\u6570\u91cf\u3001\u6d88\u8017\u3001\u6700\u4f73\u88c5\u5907\u4e0e\u8bc4\u8bed\u5206\u5e03\uff1b\u9274\u5b9a\u7ed3\u679c\u548c\u603b\u7ed3\u5747\u4fdd\u7559\u786e\u5b9a\u6309\u94ae\u3002"),
                ("V2.60", "\u65b0\u589e\u88c5\u5907\u8bc4\u5206\u8bc4\u8bed\u4e94\u6863\uff1b\u9274\u5b9a\u7ed3\u679c\u53bb\u6389\u786e\u5b9a\u6309\u94ae\u5e76\u81ea\u52a8\u5173\u95ed\uff1b\u8bc4\u5206\u8bc4\u8bed\u6309\u54c1\u8d28\u3001\u8bcd\u6761\u6570\u91cf\u3001\u8bcd\u6761\u9636\u6570\u3001\u57fa\u7840\u5c5e\u6027\u4e0e\u7279\u6b8a\u8bcd\u6761\u7efc\u5408\u8ba1\u7b97\u3002"),
                ("V2.59", "\u4fee\u590d\u8bcd\u6761\u9636\u6570\u6309\u7f29\u653e\u540e\u6570\u503c\u8bef\u5224\u4e3a\u6ee1\u9636\uff1b\u8bcd\u6761\u9636\u6570\u8ba1\u5165\u88c5\u5907\u8bc4\u5206\uff1b\u9274\u5b9a\u53f0\u65b0\u589e\u9636\u6570\u8bf4\u660e\u3002"),
                ("V2.58", "\u9274\u5b9a\u7ed3\u679c\u9010\u6761\u63ed\u6653\uff1b\u8bcd\u6761\u663e\u793a\u4e94\u9636\u7b49\u7ea7\u4e0e\u8be6\u7ec6\u6548\u679c\uff1b\u80cc\u5305\u5185\u4e0d\u53ef\u9274\u5b9a\uff0c\u4ec5\u9274\u5b9a\u53f0\u53ef\u9274\u5b9a\u3002"),
                ("V2.57", "\u79fb\u9664\u9274\u5b9a\u524d\u786e\u8ba4\u73af\u8282\uff1b\u9274\u5b9a\u5b8c\u6210\u540e\u5f39\u51fa\u7ed3\u679c\u6846\u5c55\u793a\u54c1\u8d28\u4e0e\u8bcd\u6761\uff1b\u4fee\u6b63\u5f39\u7a97\u6309\u94ae\u5e03\u5c40\u3002"),
                ("V2.56", "\u4fee\u590d\u7a7f\u6234\u4e0e\u4e00\u952e\u7a7f\u642d\u540e\u8840\u91cf\u672a\u6309\u65b0\u88c5\u5907\u4e0a\u9650\u91cd\u7f6e\uff1b\u65b0\u589e\u4e00\u952e\u5378\u4e0b\uff1b\u79fb\u9664\u4e00\u952e\u9274\u5b9a\uff0c\u5355\u4ef6\u9274\u5b9a\u6539\u4e3a\u4e13\u5c5e\u786e\u8ba4\u6846\u3002"),
    ("V2.55", "\u4e00\u952e\u5408\u6210\u5faa\u73af\u5904\u7406\u53ef\u5408\u6210\u7684\u540c\u90e8\u4f4d\u5df2\u9274\u5b9a\u88c5\u5907\uff1b\u664b\u54c1\u5408\u6210\u7ed3\u679c\u6539\u4e3a\u672a\u9274\u5b9a\uff1b\u88c5\u5907\u9762\u677f\u65b0\u589e\u4e00\u952e\u7a7f\u642d\uff0c\u6309\u54c1\u8d28\u3001\u8bcd\u6761\u4e0e\u8bc4\u5206\u62e9\u4f18\u3002"),
    ("V2.54", "\u9274\u5b9a\u53f0\u4e0e\u5408\u6210\u53f0\u88c5\u5907\u5217\u8868\u652f\u6301\u6eda\u8f6e\u6ed1\u52a8\uff1b\u4fee\u6b63\u65b0\u83b7\u5b9d\u5668\u521d\u59cb\u8bef\u663e\u5df2\u9274\u5b9a\uff1b\u88c5\u5907\u4e0a\u9650100\u4ef6\u3001\u4e39\u836f30\u4e07\u4e0a\u9650\u3002"),
    ("V2.53", "\u4fee\u6b63\u6563\u4fee\u51fb\u6740\u5f52\u5c5e\u4e0e\u590d\u6d3b\uff1b\u65b0\u589e\u4e39\u836f\u4e22\u5f03\uff1b\u4e39\u836f\u4e0a\u965030\u4e07\u3001\u88c5\u5907\u4e0a\u9650100\u53ef\u6ed1\u52a8\uff1b\u5408\u6210\u786e\u8ba4\u8b66\u544a\u3001\u4e00\u952e\u5408\u6210\u3001\u54c1\u8d28\u8bcd\u6761\u4e0a\u9650\u4e0e\u968f\u673a\u8bcd\u6761\uff1b\u664b\u54c1\u5408\u6210\u4fdd\u7559\u8bcd\u6761\u548c\u9274\u5b9a\u72b6\u6001\uff1b\u672a\u9274\u5b9a\u88c5\u5907\u663e\u793a\u54c1\u8d28\u3002"),
    ("V2.52", "\u4fee\u590d\u6563\u4fee\u8df3\u8fc7\u6b7b\u4ea1\u4fdd\u62a4\u9501\u5b9a\u4e39\u836f\u3001\u602a\u7269\u4e0d\u518d\u9501\u5b9a\u8fc7\u671f\u5728\u7ebf\u540c\u4fee\uff1b\u4fee\u6b63\u5408\u6210\u9762\u677f\u9ad8\u80cc\u5305\u884c\u6570\u4e0e\u6309\u94ae\u91cd\u53e0\uff1b\u80cc\u5305\u65b0\u589e\u88c5\u5907\u8bc4\u5206\u6392\u5e8f\u3002"),
    ("V2.51", "\u4fee\u590d\u602a\u7269\u8de8\u56fe\u9501\u5b9a\u5176\u4ed6\u540c\u4fee\u4e14\u672a\u5bf9\u540c\u4fee\u51fa\u624b\uff1b\u9274\u5b9a\u53f0\u80cc\u5305\u6587\u6848\u6539\u4e3a\u5168\u90e8\u663e\u793a\u5e76\u8865\u5145\u88c5\u5907\u8bc4\u5206\uff1b\u6d1e\u5929\u9762\u677f\u7eb3\u5165 --dg \u771f\u673a\u622a\u56fe\u6821\u9a8c\u3002"),
    ("V2.50", "\u4fee\u590d\u6d1e\u5929\u56db\u5c42\u6df7\u5143\u795e\u4e39\u672a\u6ce8\u518c\u5bfc\u81f4\u6389\u843d\u5f02\u5e38\uff1b\u5408\u6210\u9009\u62e9\u663e\u793a\u5168\u90e8\u80cc\u5305\uff1b\u5f3a\u5316\u4e0a\u9650\u6587\u6848\u4e0e100\u7ea7\u540c\u6b65\uff1b\u65b0\u589e\u4e39\u836f\u56fe\u9274\u9762\u677f\u3002"),
    ("V2.49", "\u5f3a\u5316\u4e0a\u9650100\u3001\u54c1\u8d2815\u6863\u4e0e\u767e\u5de5\u574a\u88c5\u5907\u5408\u6210\uff1b\u9274\u5b9a\u53f0\u663e\u793a\u5168\u90e8\u80cc\u5305\uff1b\u6563\u4fee\u602a\u7269\u4e92\u653b\u5e76\u62fe\u53d6\u4e39\u836f\uff1b\u65b0\u589e\u6d1e\u5929\u56db\u5c42\uff1b\u6d3b\u52a8\u62c6\u4e3a\u4e39\u836f\u3001\u5b9d\u5668\u3001\u7075\u5ba0\u4e09\u7c7b\u5355\u62bd\u3002"),
    ("V2.48", "\u88c5\u5907\u8bc4\u5206\u6539\u4e3a\u4e0e\u5f53\u524d\u6218\u529b\u53e3\u5f84\u4e00\u81f4\uff1b--help \u76f4\u63a5\u8f93\u51fa\u64cd\u4f5c\u8bf4\u660e\u5e76\u9000\u51fa\uff1b\u4e3b\u9875\u6218\u529b\u8868\u8865\u5145\u6298\u7b97\u8bf4\u660e\u3002"),
    ("V2.47", "\u6218\u529b\u4ec5\u6309\u653b\u51fb\u3001\u9632\u5fa1\u3001\u6c14\u8840\u6298\u7b97\uff1b\u5883\u754c\u3001\u4e39\u5143\u3001\u5438\u8840\u3001\u66b4\u51fb\u3001\u88c5\u5907\u7b49\u7ea7\u4e0e\u589e\u4f24\u4e0d\u518d\u76f4\u63a5\u8ba1\u5165\u6218\u529b\u3002"),
    ("V2.46", "\u4e3b\u9875\u65b0\u589e\u6218\u529b\u4e0e\u7ecf\u6d4e\u8868\uff1b\u79fb\u9664\u955c\u50cf\u5217\u8868\u4e2d\u4e0d\u53ef\u9760\u7684 jsDelivr @main \u7f13\u5b58\u6e90\uff1b\u8868\u9879\u590d\u7528 HUD \u7f13\u5b58\uff0c\u907f\u514d\u6bcf\u5e27\u91cd\u5efa\u6587\u672c\u3002"),
    ("V2.45", "\u4ea4\u4ed8\u4ef6\u6539\u56de\u660e\u6587\u5355\u6587\u4ef6\uff0c\u53bb\u9664\u5916\u5c42\u538b\u7f29\u5305\u88c5\uff1b\u6e90\u7801\u4ecd\u4fdd\u6301\u7eaf ASCII \u4e0e\u8f6c\u4e49\u3002"),
    ("V2.44", "\u5883\u754c\u6269\u5145\u81f3 520 \u4e2a\u3001\u6bb5\u4f4d\u540c\u6b65 520 \u9636\uff1b\u5883\u754c\u4e0e\u6bb5\u4f4d\u4ecd\u6309\u7d22\u5f15\u67e5\u8868\uff0c\u4e0d\u589e\u52a0\u6302\u673a\u548c\u9762\u677f\u5237\u65b0\u5f00\u9500\u3002"),
    ("V2.43", "\u8865\u4e01\uff1a\u91ce\u5916\u602a\u7269\u4e0a\u9650 25 \u53ea\u5e76\u6bcf 10 \u79d2\u8865\u8db3\uff1b\u7075\u5149\u6539\u4e3a\u53ea\u63d0\u4f9b\u670d\u4e39\u6536\u76ca\u3001\u4e0d\u518d\u653b\u51fb\u5996\u517d\uff1b\u4fee\u590d\u5730\u56fe\u8be6\u60c5\u6eda\u52a8\u540e\u5728\u7ebf\u4eba\u6570\u7a7a\u767d\uff1b\u97f3\u6548\u7ed3\u675f\u540e\u6062\u590d\u5faa\u73af\u80cc\u666f\u97f3\u4e50\u3002"),
    ("V2.42", "\u8865\u4e01\uff1a\u5883\u754c\u6269\u5145\u5230 220 \u4e2a\u3001\u6bb5\u4f4d\u6269\u5145\u5230 220 \u9636\uff1b\u4fee\u590d\u9ad8\u5883\u754c\u540e\u6bb5\u4f4d\u540d\u79f0\u505c\u5728\u7b2c 100 \u9636\u7684\u663e\u793a\u95ee\u9898\uff1b\u5883\u754c\u4e0e\u6bb5\u4f4d\u4ec5\u6309\u7d22\u5f15\u67e5\u8868\uff0c\u4e0d\u589e\u52a0\u9762\u677f\u5237\u65b0\u5f00\u9500\uff0c\u5e27\u7387\u4e0d\u56de\u9000\u3002"),
    ("V2.41", "\u6e90\u7801\u6539\u4e3a zlib/base64 \u5185\u5d4c\u6253\u5305\uff0c\u5916\u5c42\u884c\u6570\u538b\u5230 1000 \u884c\u4ee5\u5185\uff1b\u8fd0\u884c\u884c\u4e3a\u4e0e\u5b58\u6863\u517c\u5bb9\u4e0d\u53d8\u3002"),
    ("V2.40", "\u65b0\u589e\u79bb\u7ebf\u966a\u4fee\u5f00\u5173\u5e76\u9ed8\u8ba4\u5173\u95ed\uff1b\u505c\u6b62 CloudHost \u4e91\u7aef\u966a\u4fee\u5fc3\u8df3\uff0c\u771f\u5b9e\u540c\u4fee\u4ecd\u6309\u4e16\u754c\u9891\u9053\u663e\u793a\u3002"),
    ("V2.39", "\u65b0\u589e\u73a9\u5bb6\u4e0e\u540c\u4fee\u884c\u8d70\u5c3e\u8ff9\uff0c\u8db3\u8ff9\u968f\u65f6\u95f4\u6de1\u51fa\uff1b\u5c3e\u8ff9\u6309\u8ddd\u79bb\u91c7\u6837\u5e76\u9650\u5236\u540c\u5c4f\u6570\u91cf\uff0c\u907f\u514d\u5e27\u7387\u56de\u9000\u3002"),
    ("V2.38", "\u4fee\u590d PVP/\u804a\u5929\u8f6e\u8be2\u9047 429 \u65f6\u540e\u53f0\u7ebf\u7a0b\u5f02\u5e38\uff1b\u966a\u4fee\u5feb\u7167\u6539\u7528 jsDelivr \u955c\u50cf\uff0c\u5e76\u5185\u7f6e\u51fa\u751f\u70b9\u9644\u8fd1\u9ed8\u8ba4\u966a\u4fee\uff0c\u907f\u514d\u5feb\u7167\u6e90\u7f13\u5b58\u6216\u5f02\u5e38\u65f6\u540c\u4fee\u843d\u5230\u673a\u6027\u6c60\u3002"),
    ("V2.37", "\u4fee\u590d ntfy \u5fc3\u8df3\u8d85\u65f6\u65f6\u56de\u9000\u966a\u4fee\u5feb\u7167\u88ab\u4e00\u8d77\u8df3\u8fc7\u7684\u95ee\u9898\uff1b\u65b0\u589e\u5feb\u7167\u966a\u4fee\u8ba1\u6570\uff0cHUD \u533a\u5206\u5728\u7ebf\u540c\u4fee\u4e0e\u5feb\u7167\u56de\u9000\u3002"),
    ("V2.36", "\u8054\u673a\u8f6e\u8be2\u8d85\u65f6\u653e\u5bbd\u5e76\u4fdd\u7559\u5bb9\u9519\uff1b\u65b0\u589e GitHub \u966a\u4fee\u5feb\u7167\u56de\u9000\uff0cntfy \u63a5\u6536\u53d7\u9650\u65f6\u4ecd\u53ef\u770b\u5230\u4e91\u4e3b\u673a\u966a\u4fee\u3002"),
    ("V2.35", "\u4fee\u590d\u7f29\u653e\u7a97\u53e3\u4e0b\u5750\u6807\u66f4\u65b0\u8bef\u6539\u7cbe\u7075ID\u5bfc\u81f4\u540c\u4fee\u548c\u602a\u7269\u4f4d\u7f6e\u4e0d\u5237\u65b0\uff1b\u65b0\u589e\u540c\u4fee\u5934\u9876\u8840\u6761\u3002"),
    ("V2.34", "\u91cd\u542f\u540e\u65e7\u5fc3\u8df3\u4e0d\u518d\u663e\u793a\u4e3a\u672c\u8d26\u53f7\u540c\u4fee\uff1b\u540c\u4fee\u8bfb\u53d6\u4f18\u5148\u4e8e\u5fc3\u8df3\u548c\u51fa\u7ad9\u6d88\u606f\uff1bHUD \u53ea\u7edf\u8ba1\u672c\u56fe\u65b0\u9c9c\u540c\u4fee\uff1b\u5b58\u6863\u4e0e\u9080\u8bf7\u7ed1\u5b9a\u540e\u53f0\u5316\u3002"),
    ("V2.33", "\u6392\u884c\u699c\u6539\u4e3a\u540e\u53f0\u5237\u65b0\uff0c\u907f\u514d\u4e91\u7aef\u6162\u65f6\u5361\u754c\u9762\uff1b\u52a0\u5165\u52a0\u8f7d\u4e2d\u63d0\u793a\u3002"),
    ("V2.32", "\u6392\u884c\u63a8\u9001\u6539\u4e3a\u540e\u53f0\u7ebf\u7a0b\uff0c\u907f\u514d\u7f51\u7edc\u6162\u5bfc\u81f4\u7a97\u53e3\u65e0\u54cd\u5e94\uff1b\u804a\u5929/PVP\u8f6e\u8be2\u540e\u53f0\u5316\uff0c\u907f\u514d\u963b\u585e\u540c\u4fee\u5237\u65b0\u3002"),
    ("V2.31", "\u4fee\u590d\u804a\u5929/PVP\u8f6e\u8be2\u963b\u585e\u5bfc\u81f4\u540c\u4fee\u8d85\u65f6\u6d88\u5931\uff1b\u540c\u4fee\u5934\u9876\u6807\u7b7e\u589e\u52a0\u8ddd\u79bb\u3002"),
    ("V2.30", "\u4fee\u6b63\u66f4\u65b0\u6e05\u5355\u4f18\u5148\u5b98\u65b9\u6e90\uff0c\u907f\u514d\u4ee3\u7406\u7f13\u5b58\u65e7\u7248\uff1b\u540c\u4fee\u540d\u79f0\u4e0e\u8840\u91cf\u6b63\u5e38\u663e\u793a\u3002"),
    ("V2.29", "\u540c\u4fee\u5934\u9876\u663e\u793a\u540d\u79f0\u4e0e\u8840\u91cf\uff1b\u4f18\u5316\u591a\u4eba\u6807\u8bb0\u5237\u65b0\uff0c\u4fdd\u6301\u5e27\u673a\u5e27\u4f4d\u53d8\u5316\u624d\u66f4\u65b0\u6587\u5b57\u3002"),
    ("V2.28", "\u4fee\u6b63\u653b\u51fb\u76ee\u6807\uff1a\u5996\u517d/\u602a\u7269\u4ecd\u81ea\u52a8\u653b\u51fb\uff1b\u53ea\u6709\u9f20\u6807\u5de6\u952e\u624d\u80fd\u653b\u51fb\u6563\u4fee AI \u4e0e\u5176\u4ed6\u73a9\u5bb6\u3002"),
    ("V2.27", "\u4fee\u590d\u672a\u6309\u9f20\u6807\u5de6\u952e\u4e5f\u4f1a\u81ea\u52a8\u653b\u51fb\u7684\u95ee\u9898\uff1b\u73a9\u5bb6\u653b\u51fb\u6539\u4e3a\u4ec5\u5de6\u952e\u89e6\u53d1\uff0c\u70b9\u51fb\u53ef\u9009\u4e2d\u9644\u8fd1\u5996\u517d\u6216\u6563\u4fee\u3002"),
    ("V2.26", "\u79fb\u9664\u4e45\u672a\u64cd\u4f5c\u81ea\u52a8\u8fdb\u5165\u6302\u673a\uff0cH \u952e\u624b\u52a8\u6302\u673a\u4fdd\u7559\uff1b\u5176\u4f59\u6cbf\u7528 V2.25\u3002"),
    ("V2.25", "\u8f6e\u56de\u70b9\u53ea\u52a0\u6210\u5403\u4e39\u6536\u76ca\uff0c\u4e0d\u518d\u76f4\u63a5\u653e\u5927\u653b\u9632\u8840\uff1b\u4fdd\u7559\u88c5\u5907\u4f24\u5bb3\u52a0\u6210\u6e05\u7a7a\uff1b\u5176\u4f59\u6cbf\u7528 V2.24\u3002"),
    ("V2.24", "\u8f6e\u56de\u540e\u6e05\u7a7a\u88c5\u5907\u4f24\u5bb3\u52a0\u6210\uff0c\u66b4\u51fb\u4e0e\u5438\u8840\u4fdd\u7559\uff1b\u5176\u4f59\u6cbf\u7528 V2.23\u3002"),
    ("V2.23", "\u65b0\u589e60\u4e2a\u4fee\u4e3a\u5883\u754c\u4e0e100\u4e2a\u6bb5\u4f4d\uff1b\u4fee\u590dK\u56fe\u7ffb\u9875\u56fe\u53f7\u4e0e\u5728\u7ebf\u4eba\u6570\u62c6\u5206\uff1b\u7075\u5ba0\u53ea\u6253\u5996\u517d\u3001AI\u5f52\u5c5e\u62fe\u53d6\uff1b\u65e0\u6781\u9b54\u4e39\uff1b\u5feb\u6377\u952e\u9762\u677f\u6ed1\u52a8\uff1b\u5e27\u7387\u4e0d\u56de\u9000\u3002"),
    ("V2.20", "\u8865\u4e01\uff1a\u4fee\u57fa\u7840\u5c5e\u6027\u4e0a\u9650\u5728\u9ad8\u8f6e\u56de\u6b21\u6570\u65f6\u6574\u6570\u4e58\u6d6e\u70b9\u6ea2\u51fa\u4f1a\u5d29\uff08\u6539\u4e3a\u7eaf\u6574\u6570\u8ba1\u7b97\uff09\uff1b\u65b0\u589e X \u952e\u300c\u5386\u7ec3\u6218\u7ee9\u300d\u9762\u677f\uff0c\u6c47\u603b\u51fb\u6740\u3001\u6389\u843d\u3001\u670d\u4e39\u3001\u8f6e\u56de\u3001PVP\u3001\u574a\u5e02\u3001\u5728\u7ebf\u4e0e\u6302\u673a\u65f6\u957f\uff1b\u5e27\u7387\u4e0d\u56de\u9000\u3002"),
    ("V2.19", "\u8865\u4e01\uff1a\u7075\u5ba0\u6280\u80fd\u73b0\u5728\u4f1a\u6253\u771f\u4eba\u4e0e\u6563\u4fee\uff08\u4ee5\u524d\u53ea\u8ba4\u91ce\u5996\uff0c\u540c\u4fee\u7ad9\u65c1\u8fb9\u6253\u4e0d\u7740\uff09\uff1b\u4e39\u56fe\u6539\u6210\u6574\u56fe\u94fa\u6ee1\u3001\u4e0d\u518d\u4ee5\u73a9\u5bb6\u4e3a\u4e2d\u5fc3\u8ddf\u7740\u8dd1\uff0c\u5e76\u753b\u51fa\u6563\u4fee\uff08\u6a59\u70b9\uff09\u4e0e\u5176\u4ed6\u540c\u4fee\uff08\u84dd\u70b9\uff09\uff0c\u9875\u811a\u663e\u793a\u5728\u7ebf\u4e0e\u6218\u529b\u3002"),
    ("V2.18", "\u8865\u4e01\uff1a\u4fee F \u952e\u62fe\u4e0d\u4e86\u88c5\u5907\uff08\u62fe\u53d6\u51fd\u6570\u53ea\u8ba4\u4e39\u836f\uff0c\u5730\u4e0a\u7684\u88c5\u5907\u53ea\u80fd\u8e29\u7740\u81ea\u52a8\u62ff\uff09\uff0c\u73b0\u5728\u4e39\u836f\u88c5\u5907\u4e00\u8d77\u62fe \u5e76\u5206\u522b\u8ba1\u6570\uff1b\u65b0\u589e\u5de6\u4fa7\u300c\u5730\u4e0a\u6218\u5229\u54c1\u300d\u6846\uff0c\u5b9e\u65f6\u5217\u51fa\u8eab\u8fb9\u6389\u843d\u7684\u540d\u79f0\u3001\u6570\u91cf\u4e0e\u8ddd\u79bb\uff1b\u8f6e\u56de\u4e0a\u9650\u63d0\u5230 100 \u6b21\uff0c\u6bcf\u6b21\u95e8\u69db\u4e3a\u4e0a\u6b21\u7684 25000 \u500d\uff0c\u5230\u9876\u63d0\u793a\u4e0d\u53ef\u8f6e\u56de\uff1b\u6218\u529b\u786c\u4e0a\u9650\u53d6\u6d88\uff0c\u6539\u4e3a\u300c\u57fa\u7840\u5c5e\u6027\u4e0a\u9650\u300d\u2014\u2014\u57fa\u7840\u5c5e\u6027\u5230\u9876\u53ea\u5403\u5c5e\u6027\u4e39\u80fd\u9876\u5f00\uff08\u6bcf\u9897 +2% \u4e0a\u9650\uff09\uff0c\u88c5\u5907\u52a0\u7684\u5c5e\u6027\u4e0d\u53d7\u8fd9\u4e2a\u4e0a\u9650\u9650\u5236\uff1b\u4fee\u5730\u56fe\u9875\uff08K\uff09\u4e0d\u663e\u793a\u5728\u7ebf\u4eba\u6570\uff0c\u73b0\u5728\u663e\u793a\u672c\u56fe/\u4e16\u754c\u4eba\u6570\u4e0e\u6218\u529b\u3002"),
    ("V2.17", "\u8865\u4e01\uff1a\u5b98\u7f51\u642c\u5bb6\u2014\u2014\u6e38\u620f\u5185\u300c\u5b98\u7f51\u300d\u6309\u94ae\u6539\u6307\u65b0\u5efa\u7684\u5b98\u7f51\u9875\uff0c\u65e7\u7f51\u5740\u4e0d\u518d\u4f7f\u7528\uff1b\u9875\u9762\u542b\u4e0b\u8f7d\u5165\u53e3\u3001\u73a9\u6cd5\u8bf4\u660e\u3001\u4e0a\u624b\u6b65\u9aa4\u4e0e\u66f4\u65b0\u65e5\u5fd7\u3002"),
    ("V2.16", "\u8865\u4e01\uff1a\u4fee\u597d\u6392\u884c\u699c\u2014\u2014\u6b64\u524d\u6253\u5f00\u6392\u884c\u699c\u65f6\u53d6\u9519\u5b57\u6bb5\u76f4\u63a5\u62a5\u9519\uff0c\u81ea\u5df1\u7684\u540d\u5b57\u4e5f\u4ece\u4e0d\u4e0a\u699c\uff0c\u73b0\u5728\u80fd\u6b63\u5e38\u4e0a\u699c\u5e76\u663e\u793a\u540d\u6b21\uff1b\u4fee\u597d\u51fa\u5854\u6f0f\u6d1e\u2014\u2014\u5728\u901a\u5929\u5854\u6216\u79d8\u5883\u91cc\u7528\u5730\u56fe\u8be6\u60c5\u7684\u300c\u53bb\u4e0b\u4e00\u7ad9\uff0f\u53bb\u6700\u9ad8\u56fe\u300d\u4f20\u9001\uff0c\u526f\u672c\u72b6\u6001\u4f1a\u88ab\u5e26\u51fa\u5854\u5916\uff0c\u91ce\u5916\u4ece\u6b64\u4e0d\u518d\u5237\u602a\uff0c\u73b0\u5728\u4f20\u9001\u65f6\u81ea\u52a8\u7ed3\u7b97\u526f\u672c\uff1b\u65b0\u589e\u5996\u8c31\uff08L \u952e\uff09\u2014\u2014\u6309\u5996\u7edf\u8ba1\u65a9\u6740\u6570\uff0c\u6bcf\u53ea\u5996\u5341\uff0f\u4e94\u5341\uff0f\u4e8c\u767e\uff0f\u516b\u767e\u65a9\u5404\u5f97\u4e39\u5143\uff0c\u516b\u767e\u65a9\u989d\u5916\u6dec\u4f53 +0.5%\uff0c\u9762\u677f\u53ef\u770b\u5b8c\u6210\u5ea6\u3001\u8fdb\u5ea6\u6761\u4e0e\u4e0b\u4e00\u6863\u76ee\u6807\uff0c\u52a8\u4f5c\u6761\u4e5f\u52a0\u4e86\u5165\u53e3\uff1b\u5730\u56fe\u8be6\u60c5\u7684\u5728\u7ebf\u4eba\u6570\u6539\u4e3a\u53d8\u5316\u624d\u5237\u65b0\uff0c\u5e27\u8c03\u5ea6\u6309\u5b9e\u9645\u8017\u65f6\u8865\u8db3\u5341\u516d\u6beb\u79d2\uff0c\u5168\u573a\u666f\u771f\u673a\u5e27\u7387\u4e0d\u56de\u9000\u3002"),
    ("V2.15", "\u5927\u66f4\u65b0\u00b7\u4e39\u9053\u9769\u65b0\uff1a\u5220\u9664\u4e39\u706b\uff0c\u6539\u4e3a\u5e38\u9a7b\u300c\u7075\u5149\u300d\u2014\u2014\u82b1\u516b\u767e\u4e39\u5143\u89e3\u9501\uff0c\u653b\u51fb\u81ea\u52a8\u89e6\u53d1\u8303\u56f4\u4f24\u5bb3\uff0c\u670d\u4e39\u6536\u76ca +25%\uff0c\u51b7\u5374\u5341\u4e8c\u79d2\uff0c\u5f00\u5173\u4e0e\u5012\u8ba1\u65f6\u90fd\u663e\u793a\u5728\u5e95\u90e8\u52a8\u4f5c\u6761\u3002\u670d\u4e39\u4e0d\u518d\u6512\u4fee\u4e3a\uff0c\u6240\u6709\u4e39\u836f\u5165\u53e3\u5373\u52a0\u6c38\u4e45\u57fa\u7840\u5c5e\u6027\uff08\u653b\u51fb/\u9632\u5fa1/\u6c14\u8840\uff09\uff0c\u5883\u754c\u6539\u4e3a\u5bf9\u6807\u6218\u529b\u81ea\u52a8\u664b\u5347\uff0c\u6218\u529b\u591f\u5c31\u5f53\u573a\u7834\u5883\u5e76\u6ee1\u8840\uff1b\u602a\u4f24\u53bb\u6389\u6bcf\u4e0b\u81f3\u5c11\u767e\u5206\u4e4b\u4e00\u7684\u4fdd\u5e95\uff0c\u6539\u4e3a\u6309\u56fe\u7ea7\u63d0\u9ad8\u5c0f\u602a\u653b\u51fb\uff0c\u9ad8\u56fe\u7ad9\u6869\u4f1a\u66f4\u75bc\u3002\u4e00\u952e\u670d\u4e39\u9002\u914d\u5168\u90e8\u4e39\u836f\uff08\u542b\u500d\u7387\u4e39\u4e0e\u5404\u56fe\u4e13\u5c5e\u4e39\uff09\uff0c\u5168\u7a0b\u4e0d\u5f39\u5b57\u5e55\u53ea\u7559\u4e00\u6761\u6c47\u603b\u3002\u9274\u5b9a\u53f0\u91cd\u505a\uff1a\u4e0a\u534a\u5c4f\u5355\u5217\u5df2\u7a7f\u6234\u516d\u4ef6\uff0c\u4e0b\u534a\u5c4f\u80cc\u5305\u516b\u4ef6\uff0c\u70b9\u88c5\u5907\u770b\u8be6\u60c5\u3001\u70b9\u8bcd\u6761\u5c55\u5f00\u6548\u679c\u8bf4\u660e\u3002\u53f3\u4fa7\u4e8b\u4ef6\u680f\u53ef\u70b9\u5f00\u4e8b\u4ef6\u7c3f\uff0c\u5341\u516d\u884c\u4e00\u9875\u6eda\u8f6e\u7ffb\u9875\u3002\u65b0\u589e\u4e09\u5957\u968f\u56fe\u5207\u6362\u7684\u80cc\u666f\u66f2\uff08\u6e05\u5fc3/\u6218\u610f/\u5e7d\u51a5\uff09\u4e0e\u547d\u4e2d\u3001\u62fe\u4e39\u3001\u7834\u5883\u3001\u5012\u5730\u3001\u62bd\u5956\u7b49\u97f3\u6548\uff0c\u53ef\u5728\u8bbe\u7f6e\u91cc\u5355\u72ec\u5173\u95ed\u3002\u5341\u56db\u53ea\u7075\u5ba0\u5404\u6709\u72ec\u95e8\u6280\u80fd\uff08\u6251\u6740\u3001\u707c\u70e7\u3001\u56de\u8840\u3001\u51cf\u4f24\u3001\u52a0\u66b4\u51fb\u3001\u5410\u4e39\u5143\u3001\u6e05\u4e39\u6bd2\uff09\uff0c\u9762\u677f\u5199\u660e\u6548\u679c\u3002\u65b0\u589e\u4e39\u5143\u62bd\u5956\u6d3b\u52a8\uff1a\u5355\u62bd\u4e24\u767e\u3001\u5341\u8fde\u4e00\u5343\u516b\uff0c\u5956\u6c60\u542b\u500d\u7387\u4e39\u3002\u5012\u5730\u6539\u4e3a\u4e39\u836f\u5c3d\u6570\u7206\u843d\u539f\u5730\uff0c\u6309 F \u6361\u56de\uff0c\u4e0d\u518d\u88ab\u9644\u8fd1\u6563\u4fee\u541e\u6389\u3002\u4e09\u5c0a\u6563\u4fee\u6539\u4e3a\u88ab\u6253\u624d\u8fd8\u624b\uff0c\u6309\u5e8f\u9010\u56fe\u5de1\u903b\u3001\u6bcf\u56fe\u4e00\u4e2a\u65f6\u8fb0\uff0c\u5728\u7ebf\u4eba\u6570\u628a\u5b83\u4eec\u7b97\u8fdb\u53bb\u3002\u4fee\u597d\u6ca1\u6309 F \u4e5f\u4f1a\u81ea\u52a8\u5438\u4e39\u7684\u95ee\u9898\uff0c\u73b0\u5728\u53ea\u6709\u6302\u673a\u624d\u81ea\u52a8\u62fe\u53d6\u3002\u8d5b\u5b63\u6d3b\u52a8\u6362\u70bc\u4f53\u5b63\uff1a\u5168\u670d\u670d\u4e39\u6536\u76ca \u00d71.2\uff0c\u65b0\u589e\u7075\u5149\u521d\u542f\u3001\u7075\u5149\u8361\u5996\u4e8c\u767e\u3001\u62bd\u5956\u4e8c\u5341\u6b21\u3001\u672c\u5b63\u670d\u4e39\u4e94\u767e\u56db\u6761\u8d5b\u5b63\u6210\u5c31\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V2.05", "\u8865\u4e01\uff1a\u628a\u754c\u9762\u91cc\u7684\u82f1\u6587\u7f29\u5199\u79f0\u547c\u6539\u6210\u4e2d\u6587\u300c\u6563\u4fee\u300d\uff0c\u5de1\u903b\u3001\u4e70\u4e39\u3001\u88ab\u51fb\u5012\u7b49\u63d0\u793a\u4e0e\u66f4\u65b0\u8bf4\u660e\u4e0d\u518d\u51fa\u73b0\u82f1\u6587\uff1b\u73a9\u6cd5\u4e0e V2.04 \u5b8c\u5168\u4e00\u81f4\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V2.04", "\u5927\u66f4\u65b0\uff1a\u65b0\u589e\u4e71\u6597\u73a9\u6cd5\u2014\u2014\u540c\u56fe\u91cc\u7684\u540c\u4fee\u73b0\u5728\u80fd\u4e92\u76f8\u780d\uff0c\u780d\u4e2d\u6389\u8840\u3001\u6309\u767e\u5206\u6bd4\u51cf\u4f24\uff0c\u88ab\u6253\u5012\u7684\u4eba\u80cc\u5305\u91cc\u7684\u4e39\u836f\u5168\u90e8\u7206\u51fa\u6765\u5f52\u80dc\u8005\uff0c\u5012\u5730\u5f53\u573a\u6ee1\u8840\u590d\u6d3b\u53ea\u843d\u4e00\u5c42\u865a\u5f31\uff0c\u4e0d\u4f1a\u5361\u5728\u6b7b\u5faa\u73af\u91cc\u3002\u540c\u6b65\u4e0a\u7ebf\u4e09\u5c0a\u6563\u4fee\u5251\u75f4\u00b7\u65e0\u6daf\u3001\u7434\u9b54\u00b7\u758f\u5f71\u3001\u5200\u72c2\u00b7\u65ad\u5cb3\uff0c\u5404\u6309\u81ea\u8eab\u6218\u529b\u6311\u4e00\u5f20\u591f\u683c\u7684\u56fe\u5de1\u903b\uff0c\u4e00\u4e2a\u65f6\u8fb0\u6362\u4e00\u5f20\uff0c\u8def\u4e0a\u89c1\u4eba\u5c31\u6253\uff1b\u5b83\u4eec\u6253\u51fa\u7684\u4e39\u836f\u4f1a\u5148\u7b49\u96f6\u70b9\u4e00\u79d2\u518d\u6361\uff0c\u624b\u5feb\u53ef\u4ee5\u5148\u62a2\uff0c\u62a2\u5230\u624b\u7684\u4f1a\u5b58\u8fdb\u81ea\u5df1\u56ca\u4e2d\uff0c\u4f60\u6253\u5012\u5b83\u5c31\u5168\u7206\u51fa\u6765\uff0c\u9760\u8fd1\u6309 F \u80fd\u82b1\u4e39\u5143\u628a\u5b83\u62a2\u6765\u7684\u4e39\u4e70\u56de\u6765\u3002\u901a\u5929\u5854\u6539\u6210\u4e92\u4e0d\u53ef\u89c1\uff0c\u5854\u91cc\u5404\u722c\u5404\u7684\u3002\u65b0\u589e\u4e16\u754c\u804a\u5929\u9891\u9053\uff1a\u53f3\u4fa7\u300c\u804a\u5929\u300d\u6309\u94ae\u5f00\u9762\u677f\uff0c\u8f93\u5165\u6846\u56de\u8f66\u53d1\u8a00\uff0c\u53e6\u914d\u4e09\u6761\u5feb\u6377\u77ed\u8bed\uff0c\u5168\u670d\u540c\u9891\u53ef\u89c1\uff0c\u804a\u5929\u540c\u65f6\u8fdb\u53f3\u4fa7\u4e8b\u4ef6\u680f\u3002F \u952e\u5c31\u5730\u62fe\u4e39\uff0c\u8eab\u8fb9\u4e00\u5708\u4e39\u836f\u4e00\u628a\u6293\uff0c\u6302\u673a\u65f6\u81ea\u52a8\u62fe\u53d6\u3002\u66f4\u65b0\u65e5\u5fd7\u6bcf\u6761\u90fd\u80fd\u70b9\u5f00\u770b\u5168\u6587\uff0c\u6eda\u8f6e\u7ffb\u9875\u3002\u8d5b\u5b63\u9762\u677f\u6539\u6210\u6ed1\u52a8\u5217\u8868\uff0c\u4e8c\u5341\u591a\u6761\u6210\u5c31\u6eda\u8f6e\u7ffb\u9875\u3001\u53f3\u4fa7\u7bad\u5934\u4e5f\u884c\uff0c\u4e0d\u518d\u9876\u5230\u52a8\u4f5c\u6761\u3002\u8d5b\u5b63\u6d3b\u52a8\u6362\u6210\u4e71\u6597\u5b63\uff1a\u540c\u4fee\u6597\u6cd5\u3001\u51fb\u6740\u540c\u4fee\u3001\u4e16\u754c\u9891\u9053\u53d1\u8a00\u4e09\u6761\u8d5b\u5b63\u6210\u5c31\u4e0a\u7ebf\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.94", "\u8865\u4e01\uff1a\u4fee\u597d\u7834\u5883\u6210\u529f\u540e\u653b\u51fb\u6ca1\u6da8\u7684\u95ee\u9898\u2014\u2014\u7a81\u7834\u53ea\u6362\u4e86\u5883\u754c\u6570\u503c\uff0c\u5c5e\u6027\u7f13\u5b58\u6ca1\u8ddf\u7740\u5237\u65b0\uff0c\u6253\u5b8c\u90a3\u4e00\u4e0b\u5176\u5b9e\u8fd8\u5728\u7528\u65e7\u653b\u51fb\uff0c\u6218\u529b\u4e5f\u5361\u7740\u4e0d\u52a8\uff0c\u73b0\u5728\u7a81\u7834\u5f53\u573a\u91cd\u7b97\u5e76\u76f4\u63a5\u628a\u65b0\u6218\u529b\u62a5\u51fa\u6765\u3002\u65b0\u52a0\u6bcf\u65e5\u60ac\u8d4f\uff1a\u6bcf\u5f20\u56fe\u7684\u9547\u5b88 BOSS \u5f53\u5929\u9996\u6b21\u51fb\u6740\u989d\u5916\u7ed9\u4e39\u5143\u4e0e\u8be5\u56fe\u4e13\u5c5e\u4e39\uff0c\u6309\u5929\u91cd\u7f6e\uff0c\u5730\u56fe\u9875\u5e95\u90e8\u4f1a\u663e\u793a\u4eca\u5929\u5df2\u7ecf\u7834\u4e86\u51e0\u5f20\u56fe\u7684\u9547\u5b88\uff0c\u4e94\u5341\u4e03\u5f20\u56fe\u6bcf\u5929\u90fd\u80fd\u91cd\u5934\u626b\u4e00\u904d\uff0c\u6302\u673a\u4e5f\u6709\u4e86\u5f53\u5929\u7684\u5c0f\u76ee\u6807\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.93", "\u8865\u4e01\uff1a\u5730\u56fe\u8be6\u60c5\u9875\u9876\u90e8\u591a\u4e86\u300c\u53bb\u4e0b\u4e00\u7ad9\u300d\u300c\u53bb\u6700\u9ad8\u56fe\u300d\u4e24\u4e2a\u6309\u94ae\uff0c\u70b9\u4e00\u4e0b\u76f4\u63a5\u4f20\u5230\u4e0b\u4e00\u6b21\u80fd\u53bb\u7684\u5730\u56fe\u6216\u8005\u4f60\u5f53\u524d\u6253\u5f97\u52a8\u7684\u6700\u9ad8\u56fe\uff0c\u4e0d\u7528\u518d\u4e00\u9875\u9875\u7ffb\u3001\u4e5f\u4e0d\u7528\u8bb0\u56fe\u540d\uff1b\u914d\u5408\u4e0a\u9762\u7684\u4e0b\u4e00\u7ad9\u63d0\u793a\uff0c\u4e0b\u4e00\u6b65\u53bb\u54ea\u4e00\u773c\u5c31\u6e05\u695a\u3002\u987a\u624b\u5835\u4e0a\u8d5b\u5b63\u6362\u5b63\u7684\u6f0f\u6d1e\uff1a\u8d5b\u5b63\u9650\u5b9a\u56fe\u5173\u95ed\u65f6\uff0c\u8fd8\u7559\u5728\u91cc\u9762\u7684\u4eba\u4f1a\u88ab\u81ea\u52a8\u9001\u56de\u53ef\u53bb\u7684\u6700\u9ad8\u56fe\u5e76\u7ed9\u63d0\u793a\uff0c\u4e0d\u4f1a\u518d\u5728\u5df2\u7ecf\u5173\u6389\u7684\u56fe\u91cc\u7ee7\u7eed\u5237\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.92", "\u8865\u4e01\uff1a\u5730\u56fe\u8be6\u60c5\u9875\u591a\u4e00\u6761\u300c\u4e0b\u4e00\u7ad9\u300d\u6307\u5f15\uff0c\u8fb9\u6846\u91cc\u76f4\u63a5\u5199\u6e05\u4e0b\u4e00\u5f20\u80fd\u8fdb\u7684\u56fe\u53eb\u4ec0\u4e48\u3001\u8981\u591a\u5c11\u6218\u529b\u3001\u8fd8\u5dee\u591a\u5c11\uff1b\u5168\u90e8\u5730\u56fe\u90fd\u5f00\u540e\u81ea\u52a8\u6539\u6210\u8f6e\u56de\u63d0\u793a\uff0c\u544a\u8bc9\u4f60\u79bb\u4e0b\u4e00\u6b21\u8f6e\u56de\u8fd8\u5dee\u591a\u5c11\u6218\u529b\u3002\u5e95\u90e8\u300c\u4e16\u754c\u5728\u7ebf\u300d\u6539\u6210\u771f\u6b63\u7684\u5168\u4e16\u754c\u4eba\u6570\uff0c\u526f\u672c\u4e0e\u901a\u5929\u5854\u91cc\u7684\u4eba\u4e5f\u7b97\u8fdb\u6765\uff0c\u4e0d\u518d\u53ea\u6570\u5217\u8868\u91cc\u7684\u56fe\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.91", "\u8865\u4e01\uff1a\u5730\u56fe\u8be6\u60c5\u9875\u6bcf\u5f20\u56fe\u540e\u9762\u591a\u4e00\u5217\u300c\u5728\u7ebf N \u4eba\u300d\u2014\u2014\u6309\u4e16\u754c\u9891\u9053\u91cc\u4e8c\u5341\u79d2\u5185\u8fd8\u6d3b\u7740\u7684\u8eab\u5f71\u9010\u56fe\u7edf\u8ba1\uff0c\u81ea\u5df1\u6240\u5728\u7684\u90a3\u5f20\u56fe\u628a\u4f60\u7b97\u4e0a\uff0c\u9875\u9762\u5f00\u7740\u65f6\u6bcf\u79d2\u81ea\u52a8\u5237\u65b0\uff0c\u4e0d\u7528\u9000\u51fa\u53bb\u91cd\u770b\u4e00\u773c\uff1b\u5e95\u90e8\u90a3\u884c\u540c\u65f6\u7ed9\u51fa\u300c\u4e16\u754c\u5728\u7ebf\u300d\u603b\u6570\uff0c\u4eba\u591a\u7684\u56fe\u4e00\u773c\u5c31\u80fd\u770b\u51fa\u6765\uff0c\u60f3\u53bb\u51d1\u70ed\u95f9\u6216\u8005\u5728\u51b7\u95e8\u56fe\u5b89\u7a33\u5237\u4e39\u90fd\u80fd\u81ea\u5df1\u6311\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.90", "\u8865\u4e01\uff1a\u52a0\u4e00\u6761\u62c9\u65b0\u7ebf\u2014\u2014\u9080\u8bf7\u7801\u3002\u8bbe\u7f6e\u9762\u677f\u663e\u793a\u4f60\u81ea\u5df1\u7684\u516b\u4f4d\u9080\u8bf7\u7801\uff0c\u628a\u7801\u53d1\u7ed9\u670b\u53cb\uff0c\u4ed6\u5f00\u5c40\u70b9\u300c\u586b\u9080\u8bf7\u300d\u8f93\u8fdb\u53bb\uff0c\u4f60\u4fe9\u5404\u5f97\u4e00\u9897\u500d\u7387\u4e39\uff1b\u6bcf\u53f0\u673a\u5668\u53ea\u80fd\u7ed1\u4e00\u4e2a\u7801\uff0c\u7ed1\u8fc7\u7684\u4e0d\u80fd\u518d\u6539\uff0c\u9632\u6b62\u4e92\u5237\u3002\u4f60\u8fd9\u8fb9\u70b9\u300c\u9886\u5956\u300d\u5c31\u53bb\u4e91\u7aef\u6570\u4e00\u4e0b\u6709\u51e0\u4e2a\u4eba\u586b\u4e86\u4f60\u7684\u7801\uff0c\u53bb\u91cd\u540e\u6bcf\u6765\u4e00\u4e2a\u4eba\u53d1\u4e00\u9897\u500d\u7387\u4e39\uff0c\u5df2\u9886\u8fc7\u7684\u4e0d\u4f1a\u91cd\u590d\u53d1\u3002\u9080\u8bf7\u7801\u4e0e\u5b58\u6863\u7801\u5206\u5f00\uff0c\u522b\u4eba\u62ff\u5230\u9080\u8bf7\u7801\u63a8\u4e0d\u51fa\u4f60\u7684\u5b58\u6863\uff0c\u4e0d\u4f1a\u88ab\u4eba\u63a5\u7ba1\u8fdb\u5ea6\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.89", "\u8865\u4e01\uff1a\u6362\u7535\u8111\u627e\u4e0d\u56de\u8fdb\u5ea6\u8fd9\u4e00\u6761\u901a\u4e86\u3002\u539f\u6765\u5b58\u6863\u662f\u6309\u4e00\u53f0\u673a\u5668\u7684\u968f\u673a\u5b58\u6863\u7801\u5b58\u5728\u4e91\u7aef\u7684\uff0c\u6362\u53f0\u7535\u8111\u5c31\u662f\u4e00\u4e2a\u65b0\u7801\uff0c\u4e91\u7aef\u90a3\u4efd\u6839\u672c\u6ca1\u88ab\u95ee\u5230\uff0c\u6240\u4ee5\u770b\u7740\u50cf\u6ca1\u4e0a\u4e91\u3002\u73b0\u5728\u8bbe\u7f6e\u9762\u677f\u76f4\u63a5\u663e\u793a\u672c\u673a\u5b58\u6863\u7801\uff0c\u70b9\u300c\u7ee7\u627f\u300d\u8f93\u5165\u53e6\u4e00\u53f0\u673a\u5668\u7684\u5341\u4f4d\u7801\uff0c\u4e91\u7aef\u90a3\u4efd\u8fdb\u5ea6\u7acb\u523b\u63a5\u7ba1\u8fc7\u6765\uff0c\u9053\u53f7\u5883\u754c\u4e39\u836f\u88c5\u5907\u5168\u8ddf\u7740\u8d70\uff0c\u5f53\u524d\u8fdb\u5ea6\u6309\u63d0\u793a\u88ab\u66ff\u6362\u3001\u4e0d\u53e6\u7559\u5907\u4efd\u3002\u540c\u4e00\u4efd\u5b58\u6863\u7801\u53ef\u4ee5\u53cd\u590d\u7528\uff0c\u4e24\u8fb9\u8f6e\u6d41\u73a9\u4e5f\u4e0d\u4f1a\u4e22\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.88", "\u8865\u4e01\uff1a\u8f6e\u56de\u540e\u95e8\u69db\u5df2\u88ab\u6298\u5230\u6700\u4f4e\u7684\u4e00\u6279\u8001\u56fe\uff0c\u5730\u56fe\u5217\u8868\u91cc\u4e0d\u518d\u5199\u300c\u95e8\u69db \u516d\u5341\u300d\u8fd9\u79cd\u6ca1\u610f\u4e49\u7684\u6570\uff0c\u76f4\u63a5\u6807\u300c\u63d0\u524d\u89e3\u9501\u300d\uff0c\u4e00\u773c\u5c31\u77e5\u9053\u662f\u8f6e\u56de\u767d\u9001\u7684\u5f00\u8352\u533a\uff1b\u771f\u8981\u6309\u539f\u9636\u68af\u7b97\u4e5f\u8f6e\u4e0d\u5230\u5b83\u4eec\uff0c\u6807\u6e05\u695a\u66f4\u7701\u4e8b\u3002\u4e00\u952e\u670d\u4e39\u6539\u6210\u4e00\u6b21\u5403\u5e72\uff1a\u4e0d\u518d\u53d7\u6bd2\u6027\u4e0a\u9650\u4e0e\u4e09\u767e\u9897\u7684\u5faa\u73af\u4e0a\u9650\u7ea6\u675f\uff0c\u5305\u91cc\u80fd\u5403\u7684\u6309\u6d17\u9ad3\u3001\u6dec\u4f53\u3001\u9020\u5316\u3001\u6df7\u5143\u3001\u4fee\u4e3a\u4e39\u7684\u987a\u5e8f\u4e00\u8def\u5403\u5b8c\uff0c\u53ea\u62a5\u4e00\u6761\u603b\u6570\uff0c\u4e2d\u9014\u4e0d\u518d\u9010\u9897\u5f39\u5b57\u5e55\u4e0e\u98d8\u5b57\uff0c\u4e00\u6b21\u5403\u51e0\u767e\u9897\u4e5f\u4e0d\u4f1a\u5361\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.87", "\u8865\u4e01\uff1a\u4fee\u8f6e\u56de\u592a\u591a\u4e4b\u540e\u524d\u9762\u4e00\u5927\u7247\u5730\u56fe\u95e8\u69db\u663e\u793a\u4e3a\u96f6\u7684\u95ee\u9898\u2014\u2014\u95e8\u69db\u662f\u6309\u8f6e\u56de\u6b21\u6570\u6574\u9664\u4e00\u4e07\u500d\u6298\u7b97\u7684\uff0c\u8f6e\u56de\u5341\u51e0\u6b21\u4e4b\u540e\u524d\u9762\u5341\u4e5d\u5f20\u56fe\u5168\u88ab\u6574\u9664\u6210\u96f6\uff0c\u770b\u7740\u50cf\u6f0f\u6d1e\uff0c\u4e5f\u786e\u5b9e\u4e22\u4e86\u68af\u5ea6\u3002\u73b0\u5728\u7ed9\u6bcf\u5f20\u56fe\u52a0\u4e86\u968f\u56fe\u5e8f\u9012\u589e\u7684\u95e8\u69db\u4fdd\u5e95\uff08\u7b2c\u4e8c\u5f20\u516d\u5341\u3001\u7b2c\u4e09\u5f20\u4e00\u767e\u4e8c\u2026\u2026\uff09\uff0c\u8f6e\u56de\u518d\u591a\u524d\u9762\u4e5f\u4fdd\u7559\u4e00\u6761\u6e05\u6670\u7684\u9636\u68af\uff0c\u4e0d\u4f1a\u518d\u51fa\u73b0\u4e00\u6392\u96f6\uff1b\u8fd9\u4e9b\u8001\u56fe\u7684\u5b9e\u9645\u5f3a\u5ea6\u4ecd\u7136\u8fdc\u4f4e\u4e8e\u4f60\uff0c\u7167\u6837\u968f\u4fbf\u8fdb\uff0c\u53ea\u662f\u4e0d\u518d\u662f\u4e00\u4e32\u96f6\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.86", "\u8865\u4e01\uff1a\u4fee\u597d\u88ab\u602a\u7269\u6253\u53ea\u6389\u4e00\u70b9\u8840\u7684\u95ee\u9898\u2014\u2014\u539f\u6765\u4f24\u5bb3\u662f\u62ff\u602a\u7269\u653b\u51fb\u76f4\u63a5\u51cf\u4f60\u7684\u9632\u5fa1\uff0c\u4f4e\u95e8\u69db\u56fe\u7684\u602a\u653b\u51fb\u53ea\u6709\u4e2a\u4f4d\u6570\uff0c\u51cf\u5b8c\u5c31\u8d34\u5230\u4fdd\u5e95\u4e00\u8840\uff0c\u7b49\u4e8e\u65e0\u654c\u3002\u73b0\u5728\u6539\u6210\u6309\u6bd4\u4f8b\u51cf\u4f24\uff0c\u9632\u5fa1\u8d8a\u9ad8\u51cf\u5f97\u8d8a\u591a\u4f46\u6c38\u8fdc\u6253\u5f97\u51fa\u4f24\u5bb3\uff0c\u6bcf\u4e0b\u81f3\u5c11\u6389\u767e\u5206\u4e4b\u4e00\u8840\u3001\u6700\u591a\u6389\u534a\u8840\uff0c\u4e0d\u4f1a\u518d\u51fa\u73b0\u88ab\u79d2\uff1b\u540c\u65f6\u7ed9\u524d\u671f\u5730\u56fe\u8865\u4e86\u602a\u7269\u5f3a\u5ea6\u4e0b\u9650\uff0c\u524d\u51e0\u56fe\u7684\u602a\u8840\u91cf\u4e0e\u653b\u51fb\u4e0d\u518d\u662f\u4e2a\u4f4d\u6570\uff0c\u968f\u624b\u4e24\u4e0b\u5c31\u6b7b\u6ca1\u624b\u611f\uff0c\u73b0\u5728\u4f1a\u771f\u7684\u8ddf\u4f60\u6362\u8840\u3002\u5e27\u7387\u6301\u5e73"),
    ("V1.85", "\u8865\u4e01\uff1a\u8f6e\u56de\u73b0\u5728\u662f\u771f\u91cd\u7f6e\u2014\u2014\u653b\u9632\u6c14\u8840\u3001\u5883\u754c\u3001\u4fee\u4e3a\u3001\u6dec\u4f53\u3001\u7834\u5883\u5168\u56de\u5230\u521d\u59cb\uff0c\u4e0a\u4e00\u7248\u6211\u56fe\u7701\u4e8b\u7ed9\u5c5e\u6027\u4e58\u4e86\u4e00\u4e07\u500d\uff0c\u770b\u7740\u50cf\u6ca1\u91cd\u7f6e\uff0c\u8fd9\u7248\u5f7b\u5e95\u62ff\u6389\uff1b\u8f6e\u56de\u70b9\u6bcf\u4e2a +3% \u5168\u5c5e\u6027\u8fd9\u56de\u771f\u6b63\u751f\u6548\uff08\u4e4b\u524d\u53ea\u5728\u63d0\u793a\u6587\u5b57\u91cc\u5199\u7740\uff0c\u5b9e\u9645\u6ca1\u52a0\uff09\u3002\u914d\u5957\u628a\u5730\u56fe\u95e8\u69db\u6539\u6210\u6309\u8f6e\u56de\u6b21\u6570\u7b49\u6bd4\u6298\u7b97\uff1a\u6bcf\u8f6e\u56de\u4e00\u6b21\uff0c\u6240\u6709\u5730\u56fe\u7684\u95e8\u69db\u4e0e\u602a\u7269\u8840\u91cf\u653b\u51fb\u540c\u65f6\u964d\u4e00\u4e07\u500d\uff0c\u6240\u4ee5\u91cd\u7f6e\u540e\u7167\u6837\u80fd\u4e00\u8def\u5f80\u4e0a\u63a8\uff0c\u4e0d\u4f1a\u5361\u6b7b\u5728\u7b2c\u4e8c\u5f20\u56fe\u3002\u8f6e\u56de\u95e8\u69db\u6bcf\u8f6e\u56de\u4e58\u4e00\u767e\uff0c\u5c01\u9876\u5341\u56db\u6b21\u65b9\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.84", "\u8865\u4e01\uff1a\u5927\u6570\u5355\u4f4d\u7ea0\u6b63\u4e0e\u6269\u7f16\u2014\u2014\u65e0\u91cf\u4e0e\u5927\u6570\u672c\u662f\u4e24\u4e2a\u5355\u4f4d\uff08\u65e0\u91cf 10^68\u3001\u5927\u6570 10^72\uff09\uff0c\u4e0a\u4e00\u7248\u9519\u5e76\u6210\u300c\u65e0\u91cf\u5927\u6570\u300d\uff0c\u73b0\u62c6\u5f00\u5404\u5f52\u5404\u4f4d\uff1b\u5e76\u5728\u5927\u6570\u4e4b\u540e\u6309\u300a\u534e\u4e25\u7ecf\u300b\u6570\u76ee\u4f53\u7cfb\u7eed\u4e0a\u4e8c\u5341\u7ea7\uff08\u9891\u5a46\u7f57\u3001\u77dc\u7faf\u7f57\u3001\u9891\u8dcb\u7f57\u3001\u963f\u520d\u5a46\u3001\u6bd7\u5a46\u8bc3\u3001\u56a9\u50e7\u4f3d\u3001\u6bd7\u8d61\u5a46\u3001\u6bd7\u76db\u4f3d\u3001\u6bd7\u7d20\u9640\u3001\u6bd7\u5a46\u5e95\u3001\u79f0\u91cf\u3001\u4e00\u6301\u3001\u5f02\u8def\u3001\u98a0\u5012\u3001\u4e09\u672b\u8036\u3001\u6bd7\u7779\u7f57\u3001\u595a\u5a46\u7f57\u3001\u4f3a\u5bdf\u3001\u5468\u5e7f\u3001\u9ad8\u51fa\uff0c\u5230 10^152\uff09\uff0c\u6bcf\u7ea7\u4e07\u8fdb\uff0c\u518d\u5f80\u4e0a\u624d\u8f6c\u79d1\u5b66\u8ba1\u6570\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.83", "\u8865\u4e01\uff1a\u8f6e\u56de\u4eea\u5f0f\u505a\u8db3\u2014\u2014\u6210\u529f\u8f6e\u56de\u65f6\u5168\u5c4f\u91d1\u5149\u95ea\u4e00\u4e0b\u3001\u4e2d\u5fc3\u70b8\u5f00\u56db\u5341\u4e8c\u9053\u5149\u70b9\u3001\u4e09\u9053\u91d1\u73af\u6269\u6563\u3001\u5927\u5b57\u300c\u8f6e\u56de\u8f6c\u751f\u300d\u4e0a\u6d6e\u6de1\u51fa\uff0c\u8fc7\u7a0b\u7ea6\u4e00\u79d2\u534a\uff0c\u7ed3\u675f\u624d\u6062\u590d\u64cd\u4f5c\u3002\u8f6e\u56de\u540c\u65f6\u91cd\u7f6e\u57fa\u7840\u6570\u503c\uff1a\u5883\u754c\u3001\u4fee\u4e3a\u3001\u7ecf\u8109\u6bd2\u3001\u7834\u5883\u52a0\u6210\u4e0e\u6dec\u4f53\u52a0\u6210\u5168\u90e8\u5f52\u96f6\uff0c\u53ea\u7559\u4e0b\u8f6e\u56de\u70b9\u6362\u6765\u7684\u6c38\u4e45\u52a0\u6210\uff1b\u8f6e\u56de\u540e\u82e5\u6218\u529b\u4e0d\u8db3\u539f\u56fe\u4f1a\u81ea\u52a8\u9000\u56de\u53ef\u8fdb\u6700\u9ad8\u56fe\u5e76\u63d0\u793a\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.82", "\u8865\u4e01\uff1a\u5927\u6570\u5355\u4f4d\u8865\u5168\u2014\u2014\u8f7d\u4e4b\u540e\u539f\u672c\u76f4\u63a5\u8df3\u5230\u79d1\u5b66\u8ba1\u6570\uff0c\u73b0\u6309\u53e4\u5236\u8865\u4e0a\u6781\u3001\u6052\u6cb3\u6c99\u3001\u963f\u50e7\u7947\u3001\u90a3\u7531\u4ed6\u3001\u4e0d\u53ef\u601d\u8bae\u3001\u65e0\u91cf\u5927\u6570\uff0c\u5f80\u540e\u624d\u7528\u79d1\u5b66\u8ba1\u6570\uff0c\u754c\u9762\u8bfb\u8d77\u6765\u4ecd\u662f\u4e2d\u6587\u5355\u4f4d\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.81", "\u8865\u4e01\uff1a\u4fee\u4e09\u4e2a\u771f\u95ee\u9898\u2014\u2014\u5730\u56fe\u4e13\u5c5e\u4e39\uff08\u7384\u51b0\u4e39\u3001\u8d64\u708e\u4e39\u7b49\u56db\u5341\u4f59\u79cd\uff09\u539f\u5148\u6ca1\u767b\u8bb0\u8fdb\u4e39\u836f\u8868\uff0c\u6361\u5230\u4e86\u4e5f\u8fdb\u4e0d\u4e86\u80cc\u5305\u3001\u66f4\u6ca1\u6cd5\u670d\u7528\uff0c\u73b0\u5728\u5168\u90e8\u5165\u8868\u5e76\u6309\u56fe\u7ea7\u5b9a\u4ef7\uff0c\u80cc\u5305\u4e39\u836f\u884c\u6539\u4e3a\u6309\u5b9e\u9645\u6301\u6709\u52a8\u6001\u663e\u793a\uff0c\u4e0d\u518d\u53ea\u5217\u90a3\u516d\u79cd\uff1b\u8054\u673a\u5bf9\u7aef\u62ff\u5230\u5750\u6807\u540e\u88ab\u5224\u81ea\u5df1\u4eba\u76f4\u63a5\u4e22\u5f03\uff0c\u5bfc\u81f4\u540c\u4e00\u53f0\u7535\u8111\u5f00\u4e24\u4e2a\u7a97\u53e3\u4e92\u76f8\u770b\u4e0d\u89c1\uff0c\u73b0\u5df2\u6309\u8fdb\u7a0b\u8eab\u4efd\u533a\u5206\uff0c\u4e24\u4e2a\u7a97\u53e3\u80fd\u5404\u81ea\u770b\u5230\u5bf9\u65b9\uff1b\u542f\u52a8\u65f6\u4e0a\u62a5\u4e00\u6b21\u5728\u7ebf\uff0c\u5b98\u7f51\u9996\u9875\u663e\u793a\u4eca\u65e5\u5f00\u8fc7\u6e38\u620f\u7684\u4eba\u6570\uff08\u6309\u8bbe\u5907\u53bb\u91cd\uff09\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.80", "\u5927\u66f4\u65b0\uff1a\u5730\u56fe\u95e8\u69db\u6539\u6210\u4e07\u500d\u9636\u68af\u2014\u2014\u6bcf\u5f20\u5730\u56fe\u7684\u8fdb\u5165\u95e8\u69db\u662f\u4e0a\u4e00\u5f20\u7684\u4e00\u4e07\u500d\uff08\u7b2c\u4e8c\u5f20\u516d\u5341\u4e07\uff0c\u7b2c\u4e09\u5f20\u516d\u5341\u4ebf\uff0c\u4ee5\u6b64\u7c7b\u63a8\uff09\uff0c\u602a\u7269\u8840\u91cf\u4e0e\u653b\u51fb\u968f\u95e8\u69db\u540c\u9636\u62ac\u5347\uff0c\u500d\u7387\u4e39\u5806\u51fa\u6765\u7684\u6536\u76ca\u88ab\u95e8\u69db\u5438\u6536\uff0c\u4e0d\u518d\u8ba9\u6570\u503c\u4e71\u98d8\u3002\u914d\u5957\u628a\u8f6e\u56de\u505a\u6210\u957f\u7ebf\u4e3b\u8f74\uff1a\u6bcf\u8f6e\u56de\u4e00\u6b21\u5168\u5c5e\u6027\u4e0e\u8f6e\u56de\u95e8\u69db\u5404\u4e58\u4e00\u4e07\u500d\uff0c\u6b63\u597d\u5bf9\u4e0a\u6bcf\u5f20\u56fe\u4e00\u4e07\u500d\u7684\u95e8\u69db\uff0c\u4e00\u6b21\u8f6e\u56de\u63a8\u8fdb\u4e00\u5f20\u56fe\uff1b\u8f6e\u56de\u95e8\u69db\u663e\u793a\u4e0e\u5b9e\u9645\u6218\u529b\u5c01\u9876\u540c\u6b65\u3002\u6570\u5b57\u663e\u793a\u6269\u5230\u4e07\u5146\u4e4b\u4e0a\u6539\u7528\u79d1\u5b66\u8ba1\u6570\uff0c\u4e0d\u518d\u5237\u4e00\u957f\u4e32\u6570\u5b57\u3002\u8d5b\u5b63\u6d3b\u52a8\uff1a\u672c\u5b63\u8f6e\u56de\u4e0e\u65a9\u5996\u6210\u5c31\u7167\u5e38\u7d2f\u8ba1\uff0c\u65b0\u589e\u4e24\u6761\u8d5b\u5b63\u6210\u5c31\uff08\u8f6e\u56de\u5341\u6b21\u3001\u8f6e\u56de\u4e09\u5341\u6b21\uff0c\u5956\u52b1\u500d\u7387\u4e39\u4e0e\u6df7\u5143\u4e39\uff09\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.78", "\u8865\u4e01\uff1a\u7ed9\u65b0\u624b\u4e00\u5904\u7a33\u5b9a\u7684\u500d\u7387\u6765\u6e90\u2014\u2014\u767e\u5de5\u574a\uff08\u8fdb\u95e8\u95e8\u69db\u4e3a\u96f6\uff0c\u5f00\u5c40\u5c31\u80fd\u8fdb\uff09\u65b0\u589e\u5efa\u7b51\u300c\u500d\u7387\u9f9b\u300d\uff0c\u6309 F \u53d6\u4e00\u9897\u500d\u7387\u4e39\uff0c\u968f\u673a\u51b7\u5374\u7ea6\u4e24\u5206\u534a\uff1b\u53ea\u5728\u9996\u8f6e\u8f6e\u56de\u524d\u4f9b\u7ed9\uff0c\u670d\u6ee1\u4e94\u9897\u5373\u6b62\uff0c\u8001\u73a9\u5bb6\u4e0d\u80fd\u53cd\u590d\u5237\u3002\u53d6\u4e39\u63d0\u793a\u4f1a\u5199\u6e05\u5df2\u670d\u51e0\u9897\u3001\u5f53\u524d\u500d\u7387\u591a\u5c11\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.77", "\u8865\u4e01\uff1a\u500d\u7387\u4e39\u6539\u4e3a\u6bcf\u9897 +1 \u500d\u6389\u843d\u2014\u2014\u539f\u5148\u6bcf\u9897\u53ea\u6709 +0.1 \u500d\uff0c\u5403\u4e8c\u5341\u9897\u624d\u7ffb\u4e00\u500d\uff0c\u73b0\u5728\u4e00\u9897\u9876\u8fc7\u53bb\u5341\u9897\uff0c\u6389\u843d\u500d\u7387\u6309\u6574\u6570\u500d\u8d70\uff0c\u6570\u503c\u4e00\u773c\u80fd\u770b\u61c2\u3002\u65b0\u589e\u5c0f\u5c4f\u81ea\u9002\u5e94\uff1a\u542f\u52a8\u65f6\u6309\u5c4f\u5e55\u5206\u8fa8\u7387\u81ea\u52a8\u7b49\u6bd4\u7f29\u653e\u6574\u4e2a\u753b\u9762\uff08\u6700\u4f4e 0.5 \u500d\uff09\uff0c1366x768 \u7b14\u8bb0\u672c\u4e0e\u5c0f\u7a97\u53e3\u90fd\u80fd\u5b8c\u6574\u663e\u793a\uff08\u7f29\u653e\u6700\u4f4e 0.65 \u500d\uff09\uff0c\u4e0d\u518d\u88ab\u88c1\u6389\u53f3\u680f\u548c\u5e95\u680f\uff1b\u5927\u5c4f\u4fdd\u6301\u539f\u5c3a\u5bf8\u4e0d\u7f29\u653e\uff0c\u5e27\u7387\u4e0d\u53d7\u5f71\u54cd\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ("V1.76", "\u8865\u4e01\uff1a\u4fee\u7834\u5883\u4e39\u52a0\u6210\u4e22\u5931\u2014\u2014\u670d\u7834\u5883\u4e39\u6512\u7684\u63d0\u5347\u7a81\u7834\u6210\u529f\u7387\u8ba1\u6570\u539f\u5148\u4e0d\u5165\u6863\uff0c\u91cd\u5f00\u6216\u8bfb\u6863\u5373\u5f52\u96f6\uff0c\u7b49\u4e8e\u767d\u5403\uff1b\u73b0\u5728\u968f\u5b58\u6863\u4fdd\u7559\uff0c\u5e76\u5728 O \u952e\u89d2\u8272\u9762\u677f\u663e\u793a\u7834\u5883\u52a0\u6210\uff08x/3\uff0c\u7a81\u7834\u6210\u529f\u7387 +5%/\u5c42\uff09\u3002\u7a81\u7834\u5931\u8d25\u4e0d\u518d\u6beb\u65e0\u53cd\u9988\uff0c\u4f1a\u76f4\u63a5\u8bf4\u660e\u672c\u6b21\u5931\u8d25\u4e0e\u4fee\u4e3a\u6e05\u9000\u3002\u8bbe\u7f6e\u9762\u677f\u65b0\u589e\u7248\u672c\u4e0e\u8d5b\u5b63\u4fe1\u606f\u884c\uff08\u7248\u672c\u53f7\u3001\u7b2c\u51e0\u5b63\u3001\u5269\u4f59\u5929\u6570\uff09\u5e76\u5e26\u68c0\u6d4b\u66f4\u65b0\u6309\u94ae\uff0c\u73a9\u7740\u4e5f\u80fd\u67e5\u65b0\u7248\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.75', "\u8865\u4e01\uff1a\u4fee\u80cc\u5305\u770b\u4e0d\u5230\u500d\u7387\u4e39\u2014\u2014\u6c38\u4e45\u4e39\uff08\u500d\u7387\u4e39/\u9020\u5316\u4e39/\u6df7\u5143\u4e39\uff09\u539f\u5148\u6324\u5728\u666e\u901a\u4e39\u836f\u90a3\u4e00\u884c\u672b\u5c3e\u3001\u8d85\u51fa\u9762\u677f\u5bbd\u5ea6\u88ab\u6324\u51fa\u89c6\u91ce\uff0c\u73b0\u5728\u5355\u72ec\u4e00\u884c\u300c\u6c38\u4e45\u4e39\u300d\u5e76\u5404\u5e26\u4e00\u9897\u53ef\u70b9\u7684\u300c\u670d\u7528\u300d\u6309\u94ae\uff1b\u80cc\u5305\u6253\u5f00\u65f6\u62fe\u5230\u4e39\u836f\u7acb\u5373\u5237\u65b0\uff0c\u4e0d\u7528\u5173\u6389\u518d\u5f00\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.74', "\u8865\u4e01\uff1a\u4fee\u602a\u7269\u8840\u6761\u663e\u793a\u5f02\u5e38\u2014\u2014\u8840\u6761\u4f4d\u7f6e\u539f\u5148\u6309\u300c\u8840\u91cf\u53d8\u5316\u300d\u7f13\u5b58\uff0c\u602a\u7269\u79fb\u52a8\u65f6\u53ea\u66f4\u65b0\u5e95\u69fd\u3001\u7ea2\u6761\u7559\u5728\u539f\u5730\u62d6\u6210\u4e00\u6761\u6a2a\u7ebf\uff0c\u73b0\u5df2\u6309\u4f4d\u7f6e+\u8840\u91cf\u540c\u65f6\u5237\u65b0\uff0c\u7ea2\u6761\u4e25\u4e1d\u5408\u7f1d\u8ddf\u968f\u602a\u7269\uff1b\u6ee1\u8840\u65f6\u4e0d\u518d\u6302\u4e00\u6761\u65e0\u610f\u4e49\u8840\u6761\uff08\u53d7\u4f24\u624d\u51fa\u73b0\uff09\uff0cBOSS \u8840\u6761\u52a0\u7c97\u4ee5\u4fbf\u533a\u5206\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.73', "\u8865\u4e01\uff1a\u500d\u7387\u4e39\u6539\u4e3a\u5fc5\u987b\u624b\u52a8\u670d\u7528\u624d\u751f\u6548\u2014\u2014\u4e00\u952e\u670d\u4e39\u4e0d\u518d\u987a\u624b\u541e\u6389\u500d\u7387\u4e39\uff08\u6b64\u524d\u6253\u51fa\u7684\u500d\u7387\u4e39\u4f1a\u88ab\u4e00\u952e\u670d\u4e39\u81ea\u52a8\u5403\u6389\uff0c\u7b49\u4e8e\u6ca1\u7ecf\u73a9\u5bb6\u4f7f\u7528\u5c31\u6da8\u4e86\u500d\u7387\uff09\u3002\u80cc\u5305\u4e39\u836f\u680f\u65b0\u589e\u500d\u7387\u4e39/\u9020\u5316\u4e39/\u6df7\u5143\u4e39\u5e76\u53ef\u76f4\u63a5\u70b9\u51fb\u670d\u7528\uff0c\u89d2\u8272\u9762\u677f\u6389\u843d\u500d\u7387\u6539\u4e3a\u300c\u5df2\u670d N \u9897 \u00b7 \u5305\u5185 M \u9897\u672a\u751f\u6548\u300d\uff0c\u62fe\u53d6\u500d\u7387\u4e39\u65f6\u63d0\u793a\u672a\u670d\u7528\u4e0d\u52a0\u500d\u7387\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.72', "\u8865\u4e01\uff1a\u65b0\u589e\u672a\u8f6e\u56de\u6218\u529b\u4e0a\u9650\u2014\u2014\u6218\u529b\u5c01\u9876\u4e3a\u8f6e\u56de\u6240\u9700\u6218\u529b\u7684 100 \u500d\uff0c\u8fbe\u5230\u4e0a\u9650\u540e\u6253\u602a\u3001\u5403\u4e39\u4e0d\u518d\u6da8\u6218\u529b\uff08\u663e\u793a\u300c\u5df2\u5c01\u9876\u300d\uff09\uff0c\u5fc5\u987b\u8f6e\u56de\u624d\u80fd\u7ee7\u7eed\u6210\u957f\uff1bO \u952e\u89d2\u8272\u9762\u677f\u65b0\u589e\u6218\u529b\u4e0a\u9650\u4e00\u884c\uff0c\u968f\u65f6\u770b\u5230\u5c01\u9876\u7ebf\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.71', "\u8865\u4e01\uff1a\u4fee\u4e24\u4e2a\u771f\u95ee\u9898\u2014\u2014\u5207\u56fe\u540e\u4e3b\u89d2\u6d88\u5931\uff08\u91cd\u5efa\u573a\u666f\u65f6\u4e3b\u89d2\u5750\u6807\u53ea\u521d\u59cb\u5316\u4e00\u6b21\uff0c\u6362\u56fe\u540e\u4e0d\u518d\u843d\u4f4d\uff0c\u73b0\u5df2\u6bcf\u6b21\u91cd\u5efa\u90fd\u91cd\u65b0\u843d\u4f4d\uff09\uff1b\u8f6e\u56de\u6216\u8bfb\u6863\u540e\u80fd\u7559\u5728\u6218\u529b\u4e0d\u8db3\u7684\u65e7\u5730\u56fe\uff08\u8fdb\u5165\u5224\u5b9a\u53ea\u62e6\u4e3b\u52a8\u6362\u56fe\uff0c\u8bfb\u6863\u4e0e\u8f6e\u56de\u7ed5\u8fc7\uff0c\u73b0\u5df2\u7edf\u4e00\u6309\u6218\u529b/\u8f6e\u56de\u6b21\u6570/\u5883\u754c/\u8d5b\u5b63\u56db\u9053\u95e8\u69db\u6821\u9a8c\uff0c\u4e0d\u8db3\u81ea\u52a8\u9000\u56de\u53ef\u8fdb\u5165\u7684\u6700\u9ad8\u56fe\u5e76\u63d0\u793a\uff09\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.70', "\u8865\u4e01\uff1a\u5403\u4e39\u6536\u76ca\u642c\u8fdb O \u952e\u89d2\u8272\u9762\u677f\u2014\u2014\u76f4\u63a5\u5217\u51fa\u5f53\u524d\u670d\u4e39\u6536\u76ca\u500d\u6570\uff08\u57fa\u7840 1 \u500d + \u8f6e\u56de\u70b9\u6bcf\u70b9 5%\uff09\u3001\u6bd2\u6297\u4e0a\u9650\u4e0e\u5f53\u524d\u6bd2\u6027\u767e\u5206\u6bd4\uff0c\u5403\u4e39\u524d\u5148\u770b\u6e05\u8fd9\u4e00\u9897\u80fd\u5403\u5230\u591a\u5c11\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.69', "\u8865\u4e01\uff1a\u8f6e\u56de\u6539\u4e3a\u6309\u6218\u529b\u5224\u5b9a\u2014\u2014\u4e0d\u518d\u8981\u6c42\u91d1\u4e39\u5883\u754c\uff0c\u7b2c\u4e00\u6b21\u8f6e\u56de\u9700\u6218\u529b\u4e94\u4e07\uff0c\u4e4b\u540e\u6bcf\u8f6e\u56de\u4e00\u6b21\u95e8\u69db\u4e58\u4e94\u5343\u500d\uff08\u4e0a\u4e00\u6b21\u95e8\u69db \u00d75000\uff09\uff1b\u8f6e\u56de\u53f0\u4f1a\u663e\u793a\u5f53\u524d\u6240\u9700\u6218\u529b\u4e0e\u4f60\u7684\u6218\u529b\u5dee\u8ddd\uff0c\u8fbe\u4e0d\u5230\u5c31\u63d0\u793a\u5dee\u591a\u5c11\u3002\u95e8\u69db\u5b58\u5165\u5b58\u6863\uff0c\u8bfb\u6863\u4e0d\u91cd\u7f6e\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.68', "\u8865\u4e01\uff1a\u4fee\u300c\u4e0b\u8f7d\u6210\u529f\u5374\u8fd8\u662f\u65e7\u7248\u300d\u2014\u2014\u955c\u50cf\u7f13\u5b58\u53ef\u80fd\u8fd8\u6302\u7740\u4e0a\u4e00\u7248\uff0c\u73b0\u5728\u4e0b\u5b8c\u5148\u6838\u5bf9\u5305\u5185\u7248\u672c\u53f7\uff0c\u6bd4\u4e91\u7aef\u4f4e\u5c31\u81ea\u52a8\u6362\u4e0b\u4e00\u6761\u901a\u9053\uff0c\u4e0d\u518d\u628a\u65e7\u5305\u5f53\u65b0\u7248\u88c5\u4e0a\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.67', "\u4e3b\u9875\u65b0\u589e\u300c\u8fdb\u5165\u5b98\u7f51\u300d\u6309\u94ae\uff1a\u4e3b\u83dc\u5355\u4e00\u952e\u6253\u5f00\u4e0b\u8f7d\u9875\u4e0e\u66f4\u65b0\u65e5\u5fd7\uff0c\u6d4f\u89c8\u5668\u9ed8\u8ba4\u6253\u5f00\uff0c\u56fd\u5185\u901a\u9053\u4f18\u5148\uff0c\u4e0d\u5fc5\u81ea\u5df1\u627e\u5730\u5740\u3002\u4e3b\u83dc\u5355\u6309\u94ae\u91cd\u6392\u4e3a\u4e00\u5217\u4e94\u4e2a\uff0c\u7248\u672c\u53f7\u4fe1\u606f\u4e0b\u79fb\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.66', "\u8865\u4e01\uff1a\u4fee\u6e38\u620f\u5185\u300c\u68c0\u6d4b\u66f4\u65b0\u300d\u4e0b\u8f7d\u5931\u8d25\u2014\u2014\u539f\u5148\u4e0b\u8f7d\u53ea\u8ba4 GitHub \u539f\u59cb\u5730\u5740\uff0c\u56fd\u5185\u7f51\u7edc\u6253\u4e0d\u5f00\u5c31\u6574\u6761\u5931\u8d25\uff1b\u73b0\u5728\u6309\u56fd\u5185 CDN\u3001\u52a0\u901f\u901a\u9053\u3001\u539f\u7ad9\u4f9d\u6b21\u91cd\u8bd5\uff0c\u4efb\u4f55\u4e00\u6761\u901a\u5c31\u80fd\u66f4\u5b8c\u3002\u4e91\u7aef\u6e05\u5355\u4e5f\u5e26\u4e0a\u955c\u50cf\u5217\u8868\uff0c\u65e7\u7248\u68c0\u6d4b\u66f4\u65b0\u540c\u6837\u53d7\u76ca\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.65', "\u8865\u4e01\uff1a\u6d1e\u5929\u5404\u5c42\u6389\u843d\u5206\u5316\u2014\u2014\u7b2c\u4e8c\u5c42\u8d77\u6389\u300c\u500d\u7387\u4e39\u300d\uff0c\u7b2c\u4e09\u5c42\u540c\u65f6\u6389\u500d\u7387\u4e39\u4e0e\u65b0\u7684\u9ad8\u7ea7\u5c5e\u6027\u4e39\u300c\u6df7\u5143\u4e39\u300d\uff08\u670d\u4e0b\u6c38\u4e45\u57fa\u7840\u5c5e\u6027 +3%\uff0c\u662f\u9020\u5316\u4e39\u7684\u4e09\u500d\uff09\uff1b\u7b2c\u4e09\u5c42\u95e8\u69db\u62ac\u5230\u8f6e\u56de\u4e09\u6b21\u4e14\u5883\u754c\u4e09\u5341\u5c42\u3002\u500d\u7387\u4e39\u4e0e\u6df7\u5143\u4e39\u90fd\u4e0d\u5403\u500d\u7387\u52a0\u6210\uff0c\u907f\u514d\u8d8a\u53e0\u8d8a\u79bb\u8c31\u3002\u6d1e\u5929\u9875\u540c\u6b65\u663e\u793a\u5404\u5c42\u6389\u843d\u4e0e\u95e8\u69db\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.64', "\u5927\u66f4\u65b0\uff1a\u6389\u843d\u500d\u7387\u6539\u6210\u771f\u6b63\u7684\u517b\u6210\u7ebf\u2014\u2014\u65b0\u589e\u300c\u500d\u7387\u4e39\u300d\uff0c\u6bcf\u9897\u6c38\u4e45 +0.1 \u500d\u6389\u843d\uff0c\u500d\u7387\u8d8a\u9ad8\u7206\u4e39\u4e00\u6b21\u7ed9\u5f97\u8d8a\u591a\uff0c\u5355\u9897\u6570\u503c\u4e0d\u518d\u4e71\u6da8\uff1b\u63a5\u53d6\u500d\u7387\u9760\u5403\u4e39\u800c\u4e0d\u662f\u9760\u56fe\u7ea7\u968f\u673a\u3002\u65b0\u589e\u6d1e\u5929\u526f\u672c\u72ec\u7acb\u9875\u9762\uff1a\u526f\u672c\u4e0d\u518d\u6df7\u5728\u5730\u56fe\u5217\u8868\u91cc\uff0c\u53f3\u4fa7\u300c\u6d1e\u5929\u300d\u6309\u94ae\u5355\u5f00\u4e00\u9875\uff0c\u4e09\u5c42\u95e8\u69db\u3001\u5f00\u653e\u6761\u4ef6\u3001\u8fdb\u5165\u6309\u94ae\u4e00\u76ee\u4e86\u7136\u3002\u5404\u56fe\u602a\u7269\u653b\u51fb\u529b\u968f\u56fe\u7ea7\u62ac\u5347\uff08\u6bcf\u7ea7 +5%\uff09\uff0c\u9ad8\u56fe\u4e0d\u518d\u7ad9\u7740\u786c\u5403\u3002\u529f\u80fd\u56fe\u767e\u5de5\u574a\u5f7b\u5e95\u505c\u5237\u602a\uff1a\u4e0d\u518d\u5237\u5c0f\u602a\u4e0e BOSS\uff0c\u8fdb\u53bb\u5c31\u662f\u7eaf\u574a\u5e02\u3002\u8d5b\u5b63\u6d3b\u52a8\uff1a\u9650\u5b9a\u56fe\u500d\u7387\u4e39\u6389\u7387\u7ffb\u500d\uff1b\u65b0\u589e\u4e09\u6761\u8d5b\u5b63\u6210\u5c31\uff08\u500d\u7387\u4e39\u5341\u9897\u3001\u500d\u7387\u5230\u4e09\u500d\u3001\u6d1e\u5929\u4e09\u5c42\u901a\u5173\uff09\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.54', "\u5927\u66f4\u65b0\uff1a\u65b0\u589e\u8f6e\u56de\u6392\u884c\u699c\u2014\u2014\u6309\u8f6e\u56de\u70b9\u6570\u6392\u540d\uff0c\u524d\u5341\u91cc\u6bd4\u7684\u662f\u8f6e\u56de\u6b21\u6570\u4e0e\u5883\u754c\uff0c\u4e0d\u6bd4\u88c5\u5907\uff1b\u6bcf\u4e94\u5206\u949f\u81ea\u52a8\u4e0a\u4f20\u3001\u9762\u677f\u53ef\u624b\u52a8\u5237\u65b0\uff0c\u5b98\u7f51\u4e0b\u8f7d\u9875\u540c\u6b65\u5c55\u793a\u524d\u5341\u3002\u65b0\u624b\u4e0a\u624b\u63d0\u901f\u2014\u2014\u5f00\u5c40\u4e5d\u5341\u79d2\u5185\u5fc5\u5b9a\u7206\u51fa\u7b2c\u4e00\u9897\u4e39\uff0c\u9996\u6b21\u62fe\u4e39\u4e0e\u9996\u6b21\u6dec\u4f53\u5206\u522b\u5f39\u6210\u5c31\u3002\u8d5b\u5b63\u9650\u5b9a\u56fe\u8865\u4e0a\u5012\u8ba1\u65f6\u63d0\u793a\uff1a\u672a\u5f00\u653e\u7684\u56fe\u76f4\u63a5\u544a\u8bc9\u73a9\u5bb6\u662f\u54ea\u4e00\u5b63\u3001\u8fd8\u8981\u7b49\u51e0\u5929\uff1b\u6bcf\u5b63\u6700\u540e\u4e09\u5929\u5f00\u300c\u5f00\u5b63\u72c2\u6b22\u300d\uff0c\u8d5b\u5b63\u52a0\u6210 +20%\u3001\u7206\u4e39\u500d\u7387\u51fa\u73b0\u7387\u4e0a\u6d6e\uff0c\u9519\u8fc7\u8981\u7b49\u4e0b\u4e00\u5b63\u3002\u65b0\u589e\u4e24\u6761\u8d5b\u5b63\u6210\u5c31\uff08\u5f00\u5b63\u8fdb\u9650\u5b9a\u56fe\u3001\u699c\u4e0a\u6709\u540d\uff09\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.44', "\u8865\u4e01\uff1a\u4e91\u7aef\u8bfb\u53d6\u6539\u6210\u56fd\u5185\u955c\u50cf\u4f18\u5148\u2014\u2014\u6e05\u5355\u4e0e\u5b89\u88c5\u5305\u5148\u8d70\u56fd\u5185\u52a0\u901f\u901a\u9053\uff08ghfast.top\u3001gh-proxy.com\uff09\uff0c\u5931\u8d25\u624d\u56de\u843d GitHub \u539f\u59cb\u5730\u5740\u548c\u6d88\u606f\u9891\u9053\uff0c\u56fd\u5185\u73a9\u5bb6\u6253\u5f00\u66f4\u65b0\u9875\u4e0e\u68c0\u67e5\u66f4\u65b0\u4e0d\u518d\u5361\u5728\u6253\u4e0d\u5f00\u7684\u57df\u540d\u4e0a\uff1b\u5404\u5e73\u53f0\u65e7\u7248\u672c\u4e00\u5f8b\u4fdd\u7559\uff0c\u4e0d\u518d\u6e05\u7406\uff0c\u53ef\u968f\u65f6\u56de\u9000\uff1b\u53d1\u7248\u6d41\u7a0b\u6bcf\u8f6e\u540c\u6b65 GitHub \u53d1\u884c\u7248\u3001\u56fd\u5185\u955c\u50cf\u3001\u6d88\u606f\u9891\u9053\u4e09\u5904"),
    ('V1.43', "\u8865\u4e01\uff1a\u52a0\u5165\u7206\u4e39\u500d\u7387\u2014\u2014\u5730\u4e0a\u4e39\u836f\u5e26 x2/x3/x5 \u500d\u7387\uff0c\u968f\u56fe\u7ea7\u63d0\u9ad8\u51fa\u73b0\u6982\u7387\uff08\u4e00\u5c42\u591a\u4e3a\u5355\u9897\uff0c\u6df1\u5c42\u5e38\u89c1\u4e09\u500d\u4e94\u500d\uff09\uff0c\u62fe\u53d6\u6309\u500d\u7387\u5165\u5e93\uff0c\u754c\u9762\u63d0\u793a\u4e58\u51e0\uff1b\u6536\u76ca\u9760\u500d\u7387\u653e\u5927\u800c\u4e0d\u662f\u628a\u5355\u9897\u6570\u503c\u5806\u5927\uff0c\u540e\u671f\u4e0d\u81f3\u4e8e\u6570\u5b57\u5931\u63a7\u3002\u6570\u503c\u5355\u4f4d\u7edf\u4e00\u7528\u4e07/\u4ebf/\u5146/\u4eac/\u5793\u8fd9\u4e00\u5957\uff0c\u4e0d\u518d\u5199\u300c\u4e07\u4ebf\u300d\u8fd9\u79cd\u6df7\u7528\u8bf4\u6cd5\u3002\u4fee\u602a\u7269\u6389\u843d\u6dec\u4f53\u4e39\u65f6\u7684\u5d29\u6e83\uff1a\u4e39\u836f\u8868\u91cc\u6f0f\u4e86\u8fd9\u4e2a\u6761\u76ee\uff0c\u7b2c 4 \u7ea7\u4ee5\u4e0a\u7684\u56fe\u6bcf\u6389\u51fa\u4e00\u9897\u6dec\u4f53\u4e39\u5c31\u4f1a\u62a5\u9519\u4e2d\u65ad\uff08\u7ea6\u6bcf\u4e8c\u5341\u9897\u4e39\u4e2d\u4e00\u6b21\uff09\uff0c\u73b0\u5728\u8865\u9f50\u3002\u6d1e\u5929\u526f\u672c\u56fe\u7ea7\u6f0f\u6d1e\u4e0e\u8f6e\u53f0\u3001\u5c42\u95e8\u3001\u4e00\u952e\u670d\u4e39\u89c1\u4e0a\u4e00\u6761\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.42', "\u8865\u4e01\uff1a\u4fee\u6d1e\u5929\u526f\u672c\u7684\u56fe\u7ea7\u6f0f\u6d1e\u2014\u2014\u526f\u672c\u6cbf\u7528\u5730\u56fe\u5e8f\u53f7\u5f53\u7b49\u7ea7\uff0c\u5bfc\u81f4\u6d1e\u5929\u4e00\u5c42\u6302\u673a\u6bcf\u4e94\u79d2\u6da8 1.2% \u5c5e\u6027\u3001\u836f\u5703\u4e0e\u5546\u4f1a\u76f4\u63a5\u7ed9\u7ec8\u5c40\u4e39\u836f\uff1b\u73b0\u5728\u526f\u672c\u6309\u5404\u81ea\u7b49\u7ea7\uff0812/24/36 \u7ea7\uff09\u7ed3\u7b97\uff0c\u6536\u76ca\u56de\u5230\u6b63\u5e38\u68af\u5ea6\u3002\u4fee\u6d1e\u5929\u4e09\u5c42\u300c\u8f6e\u53f0\u300d\u5efa\u7b51\u70b9\u4e86\u6ca1\u53cd\u5e94\uff08\u540d\u5b57\u4e0e\u8f6e\u56de\u53f0\u4e0d\u5339\u914d\uff09\uff0c\u73b0\u5728\u6b63\u5e38\u8fdb\u5165\u8f6e\u56de\u3002\u4fee\u300c\u5c42\u95e8\u300d\u5efa\u7b51\u539f\u5148\u53ea\u4f1a\u56de\u8840\uff0c\u6539\u4e3a\u8d70\u8fdb\u4e0b\u4e00\u5c42\u6d1e\u5929\u5e76\u6309\u95e8\u69db\u6821\u9a8c\u3002\u5e95\u90e8\u52a8\u4f5c\u6761\u65b0\u589e\u300c\u4e00\u952e\u670d\u4e39\u300d\u6309\u94ae\uff1a\u6309\u6bd2\u6027\u4e0a\u9650\u4e00\u6b21\u5403\u5b8c\u80fd\u5403\u7684\u4e39\uff0c\u9f20\u6807\u70b9\u5373\u53ef\uff0c\u4e0d\u5fc5\u9010\u9897\u70b9\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.41', "\u5927\u66f4\u65b0\uff1a\u65b0\u589e\u6d1e\u5929\u526f\u672c\u2014\u2014\u4e09\u5f20\u8fde\u4f53\u526f\u672c\u56fe\uff0c\u7b2c\u4e8c\u5f20\u9700\u8f6e\u56de\u4e00\u6b21\u3001\u7b2c\u4e09\u5f20\u9700\u8f6e\u56de\u4e00\u6b21\u4e14\u5883\u754c\u4e09\u5341\u5c42\uff0c\u6c38\u4e45\u5c5e\u6027\u4e39\u300c\u9020\u5316\u4e39\u300d\u53ea\u5728\u526f\u672c\u4ea7\u51fa\uff1b\u6302\u673a\u6539\u4e3a\u4ee5\u57fa\u7840\u5c5e\u6027\u4e3a\u4e3b\uff08\u6dec\u4f53\u901f\u5ea6\u7ea6\u4e3a\u539f\u6765\u4e94\u500d\uff09\uff0c\u53ea\u4fdd\u7559\u5c11\u91cf\u4e39\u5143\u3001\u4e0d\u518d\u51fa\u4e39\uff1b\u670d\u4e39\u6240\u83b7\u4fee\u4e3a\u4e0e\u6dec\u4f53\u968f\u8f6e\u56de\u70b9\u6570\u52a0\u6210\uff08\u6bcf\u70b9 +5%\uff09\uff1b\u73b0\u6709\u666e\u901a\u5730\u56fe\u95e8\u69db\u6309\u7b49\u6bd4\u9636\u68af\u91cd\u6392\uff0c\u8d8a\u5f80\u540e\u8de8\u5ea6\u8d8a\u5927\uff0c\u4e39\u836f\u6536\u76ca\u968f\u56fe\u7ea7\u540c\u6b65\u62ac\u9ad8\u3002\u8d5b\u5b63\u6d3b\u52a8\uff1a\u526f\u672c\u4ea7\u51fa\u968f\u8d5b\u5b63\u500d\u7387\u4e0a\u6d6e\uff0c\u65b0\u589e\u4e24\u6761\u8d5b\u5b63\u6210\u5c31\uff08\u526f\u672c\u5f97\u9020\u5316\u4e39\u4e09\u9897\u3001\u526f\u672c\u901a\u5173\u4e94\u6b21\uff09\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.31', "\u8865\u4e01\uff1a\u6e05\u5355\u4e3b\u5730\u5740\u6539\u4e3a\u968f\u7248\u672c\u4e00\u8d77\u53d1\u5e03\u7684\u6e05\u5355\u6587\u4ef6\uff08latest \u56fa\u5b9a\u5730\u5740\uff0c\u53d1\u7248\u5373\u751f\u6548\uff0c\u4e0d\u53d7\u955c\u50cf\u7f13\u5b58\u5ef6\u8fdf\u5f71\u54cd\uff09\uff0cjsDelivr \u955c\u50cf\u9000\u4e3a\u5907\u7528\uff0c\u6d88\u606f\u955c\u50cf\u515c\u5e95\u3002\u4e0a\u4e00\u7248\u628a\u955c\u50cf\u653e\u7b2c\u4e00\u4f4d\uff0c\u53d1\u7248\u540e\u955c\u50cf\u8981\u7b49\u7f13\u5b58\u8fc7\u671f\u624d\u8ba4\u65b0\u7248\u672c\uff0c\u8fd9\u91cc\u7ea0\u6b63\u3002\u5404\u573a\u666f\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.30', "\u8865\u4e01\uff1a\u66f4\u65b0\u6e90\u6362\u6210\u56fd\u5185\u53ef\u76f4\u8fde\u7684\u56fa\u5b9a\u5730\u5740\u2014\u2014\u6e05\u5355\u5148\u8bfb jsDelivr \u955c\u50cf\uff08\u5927\u9646\u8bbf\u95ee\u5feb\u3001\u5730\u5740\u4e0d\u53d8\uff09\uff0c\u518d\u9000\u5230\u539f\u4e91\u7aef\u5730\u5740\u4e0e\u6d88\u606f\u955c\u50cf\uff1b\u4e0b\u8f7d\u5b89\u88c5\u4f9d\u6b21\u5c1d\u8bd5\u6e05\u5355\u91cc\u7684\u4e3b\u5730\u5740\u4e0e\u5907\u7528\u955c\u50cf\uff0c\u5931\u8d25\u81ea\u52a8\u91cd\u8bd5\u4e24\u6b21\u3002\u73a9\u5bb6\u7aef\u4e0d\u518d\u56e0\u4e3a\u4e00\u4e2a\u6e90\u88ab\u9650\u6d41\u5c31\u67e5\u4e0d\u5230\u65b0\u7248\u672c\u3002\u5404\u573a\u666f\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.29', "\u5927\u66f4\u65b0\uff1a\u65b0\u589e\u300c\u8f6e\u56de\u53f0\u300d\u2014\u2014\u53ea\u8bbe\u5728\u529f\u80fd\u5730\u56fe\u767e\u5de5\u574a\uff0c\u5883\u754c\u5230\u91d1\u4e39\uff08\u7b2c 20 \u5c42\uff09\u540e\u53ef\u8f6e\u56de\uff1a\u5883\u754c\u5f52\u96f6\u3001\u4fee\u4e3a\u6e05\u7a7a\u3001\u4e39\u5143\u4e0e\u4e39\u836f\u4fdd\u7559\uff0c\u6309\u5230\u8fbe\u5883\u754c\u6298\u7b97\u8f6e\u56de\u70b9\uff0c\u6bcf\u70b9\u6c38\u4e45 +3% \u5168\u5c5e\u6027\uff0c\u8f6e\u56de\u6b21\u6570\u4e0e\u70b9\u6570\u5165\u6863\uff1b\u8fde\u6309\u4e24\u6b21\u624d\u6267\u884c\u3002\u5730\u56fe\u8be6\u60c5\u9875\u6539\u4e3a\u5355\u5217\u4e0a\u4e0b\u6ed1\u52a8\uff08\u6eda\u8f6e / \u6309\u94ae\u7ffb\u9875\uff09\uff0c\u4e0d\u518d\u4e00\u5c4f\u6324\u6210\u51e0\u5217\u300257 \u5f20\u5730\u56fe\u5404\u6dfb\u4e00\u5ea7\u7279\u8272\u5efa\u7b51\uff0c\u6309 F \u4e92\u52a8\u4ea7\u51fa\u5404\u4e0d\u76f8\u540c\uff1a\u5c71\u95e8\u7891\u53c2\u609f\u52a0\u4fee\u4e3a\u3001\u8bb8\u613f\u4e95\u56de\u8840\u3001\u7075\u7530\u91c7\u4e39\u3001\u85cf\u5b9d\u6d1e\u638f\u4e39\u5143\u3001\u8bd5\u5251\u77f3\u53ec\u8bd5\u70bc\u3001\u7948\u661f\u53f0\u6362\u8d5b\u5b63\u70b9\u6570\u3001\u8001\u6811\u836b\u7597\u4f24\u3001\u4e39\u971e\u7089\u7194\u4e39\u3001\u5996\u9aa8\u5806\u7206\u4e39\u3001\u9759\u5fc3\u6d1e\u6dec\u4f53\u3002\u8d5b\u5b63\u6d3b\u52a8\uff1a\u672c\u8f6e\u8f6e\u56de\u6240\u5f97\u70b9\u6570\u6309\u8d5b\u5b63\u500d\u7387\u4e0a\u6d6e\uff0c\u5e76\u65b0\u589e\u4e24\u6761\u8d5b\u5b63\u6210\u5c31\uff08\u8d5b\u5b63\u5185\u8f6e\u56de\u4e00\u6b21\u3001\u8f6e\u56de\u53f0\u53c2\u609f\u4e94\u6b21\uff09\u3002\u4e91\u7aef\u66f4\u65b0\u6539\u4e3a\u591a\u6e90\u91cd\u8bd5\uff1a\u4e3b\u6e90\u5931\u8d25\u81ea\u52a8\u6362\u5907\u7528\u955c\u50cf\u5e76\u91cd\u8bd5\u4e24\u6b21\uff0c\u4ecd\u5931\u8d25\u4f1a\u63d0\u793a\u5230\u5b98\u7f51\u624b\u52a8\u4e0b\u8f7d\u3002\u5168\u573a\u666f\u771f\u673a\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.19', "\u8865\u4e01\uff1a\u4fee\u590d\u6302\u673a\u8d54\u672c\u2014\u2014\u6302\u673a\u65f6\u4eba\u4e0d\u52a8\u4e5f\u4e0d\u8fd8\u624b\uff0c\u5374\u7167\u6837\u6328\u780d\uff0c\u5b9e\u6d4b\u7b2c 26 \u56fe\u6302\u673a 200 \u79d2\u5012\u5730 91 \u6b21\uff0c\u4fee\u4e3a\u3001\u4e39\u5143\u4e0e\u4e39\u836f\u4e00\u8def\u5f80\u4e0b\u6389\uff1b\u73b0\u5728\u6302\u673a\uff08\u542b\u4e45\u672a\u64cd\u4f5c\u81ea\u52a8\u6302\u673a\uff09\u6309\u6c60\u4e2d\u6253\u5750\u5904\u7406\uff0c\u91ce\u602a\u4f24\u5bb3\u5f52\u96f6\u3002\u4fee\u590d\u6302\u673a\u3001\u836f\u5703\u3001\u5546\u4f1a\u4e0e\u79bb\u7ebf\u6536\u76ca\u7684\u4e39\u836f\u6c60\uff1a\u9752\u4e91\u5c71\u4e0e\u767e\u5de5\u574a\u4e0d\u518d\u767d\u9001\u9ad8\u9636\u56fe\u4e13\u5c5e\u4e39\uff0c\u6539\u6309\u6240\u5728\u5730\u56fe\u7b49\u7ea7\u51fa\u4e39\uff1b\u6302\u673a\u4e39\u5143\u968f\u56fe\u7ea7\u9012\u589e\u3002\u65b0\u589e\u300c\u4e00\u952e\u5f3a\u5316\u300d\uff1a\u88c5\u5907\u9762\u677f\u5e95\u90e8\u6309\u94ae\uff0c\u6309\u6700\u5f31\u90e8\u4f4d\u9010\u7ea7\u6dec\u70bc\uff0c\u76f4\u5230\u4e39\u5143\u4e0d\u591f\u6216\u5168\u90e8 +15\u3002\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.18', "\u8865\u4e01\uff1a\u4fee\u590d\u8d5b\u5b63\u8f6e\u6362\u540e\u73a9\u5bb6\u4ecd\u7559\u5728\u5df2\u5173\u95ed\u7684\u8d5b\u5b63\u9650\u5b9a\u56fe\u91cc\u7ee7\u7eed\u5237\u602a\uff08\u8981\u91cd\u5f00\u6e38\u620f\u624d\u4f1a\u88ab\u8bf7\u51fa\uff09\uff0c\u73b0\u5728\u8d5b\u5b63\u4e00\u5230\u70b9\u81ea\u52a8\u8bf7\u51fa\u5e76\u63d0\u793a\u65b0\u8d5b\u5b63\u7684\u9650\u5b9a\u56fe\uff0c\u4e0e\u8bfb\u6863\u884c\u4e3a\u4e00\u81f4\uff1b\u65b0\u589e\u300c\u4e00\u952e\u7194\u4e39\u300d\uff1a\u5e95\u90e8\u52a8\u4f5c\u6761\u65b0\u589e\u6309\u94ae\uff0c\u4e00\u6b21\u628a\u540c\u540d\u4e09\u9897\u7684\u4e39\u836f\u4ece\u5f15\u6c14\u4e39\u4e00\u8def\u7194\u5230\u7834\u5883\u4e39\uff08\u4e39\u623f\u4e92\u52a8\u6539\u4e3a\u540c\u6837\u4e00\u952e\u7194\u5b8c\uff09\uff0c\u4e0d\u5fc5\u53cd\u590d\u6309 Q\u3002\u5404\u9762\u677f\u4e0e\u5168\u573a\u666f\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.17', "\u65b0\u589e\u79bb\u7ebf\u6536\u76ca\uff1a\u4e0b\u6b21\u5f00\u5c40\u6309\u79bb\u5f00\u65f6\u957f\uff08\u4e0a\u9650 8 \u5c0f\u65f6\uff09\u7ed3\u7b97\u4e39\u5143\u3001\u4e39\u836f\u4e0e\u6dec\u4f53\uff0c\u7ed3\u7b97\u5f39\u51fa\u300c\u79bb\u7ebf\u6536\u76ca\u300d\u63d0\u793a\uff1b\u91d1\u989d\u968f\u6240\u5728\u5730\u56fe\u7b49\u7ea7\u63d0\u5347\u3002\u4fee\u590d\uff1a\u5173\u7a97\u53e3\u65f6\u5b58\u6863\u53ea\u8d70\u540e\u53f0\u7ebf\u7a0b\uff0c\u8fdb\u7a0b\u9000\u51fa\u8fc7\u5feb\u4f1a\u4e22\u6389\u6700\u540e\u4e00\u6b21\u4e91\u7aef\u4e0a\u4f20\uff08\u672c\u5730\u6709\u3001\u4e91\u7aef\u65e0\uff09\uff0c\u73b0\u5728\u9000\u51fa\u65f6\u540c\u6b65\u4e0a\u4f20\u4e00\u6b21\u518d\u5173\uff1b\u672c\u5730\u5b58\u6863\u5f88\u65b0\u65f6\u4e0d\u518d\u7b49\u4e91\u7aef\u8bf7\u6c42\uff0c\u5f00\u5c40\u66f4\u5feb\u3002\u5404\u9879\u9762\u677f\u4e0e\u573a\u666f\u56de\u5f52\u901a\u8fc7\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.16', "\u5927\u66f4\u65b0\uff1a\u65b0\u589e\u529f\u80fd\u5730\u56fe\u300c\u767e\u5de5\u574a\u300d\u2014\u2014\u95e8\u69db 0\u3001\u5f00\u5c40\u5373\u5165\uff0c\u574a\u5185\u4e0d\u8bbe\u6302\u673a\u6c60\u3001\u4e0d\u4ea7\u9ad8\u7ea7\u6389\u843d\uff08\u6389\u843d\u4e0e\u9274\u5b9a\u6309\u6700\u4f4e\u56fe\u7ea7\u7ed3\u7b97\uff0c\u574a\u5185 16 \u5ea7\u5efa\u7b51\uff09\u3002\u574a\u5185\u5efa\u7b51\u6309 F \u4e92\u52a8\uff1a\u4e3b\u6bbf\u6253\u5750\u3001\u4e39\u623f\u7194\u4e39\u3001\u836f\u5703\u91c7\u4e39\u3001\u70bc\u5668\u574a\u5f00\u88c5\u5907\u3001\u9274\u5b9a\u53f0\u5f00\u9274\u5b9a\u3001\u60ac\u8d4f\u680f\u5f00\u4efb\u52a1\u3001\u4ed3\u5e93\u5f00\u80cc\u5305\u3001\u7075\u5ba0\u680f\u5f00\u7075\u5ba0\u3001\u4f20\u9001\u9635\u5f00\u5730\u56fe\u3001\u796d\u575b\u5f00\u8d5b\u5b63\u3001\u5b9d\u9601\u6362\u7834\u5883\u4e39\uff1b\u65b0\u589e\u529f\u6cd5\u7891\uff0830 \u4e39\u5143\u53c2\u609f +0.1% \u57fa\u7840\u5c5e\u6027\uff09\u3001\u5ba2\u6808\uff08\u56de 60% \u6c14\u8840\u5e76\u81ea\u52a8\u5b58\u76d8\uff09\u3001\u5546\u4f1a\uff0860 \u4e39\u5143\u6362\u4e39\uff0c\u4ea7\u51fa\u968f\u8d5b\u5b63\u500d\u7387\uff09\u3001\u5360\u661f\u53f0\uff08\u8d5b\u5b63\u70b9\u6570\u4e0e\u4e39\u5143\u5404 +12\uff09\u3001\u64c2\u53f0\uff08\u53ec\u64c2\u4e3b\uff0c\u4e39\u5143 +20\uff09\u3002\u80cc\u5305\u65b0\u589e I \u952e\u9500\u6bc1\uff1a\u8fde\u6309\u4e24\u6b21\u9500\u6bc1\u80cc\u5305\u5168\u90e8\u88c5\u5907\u5e76\u6309\u54c1\u8d28\u56de\u6536\u4e39\u5143\uff1b\u80cc\u5305\u5e95\u90e8\u6709\u63d0\u793a\u3002\u5883\u754c\u4ece 69 \u5c42\u6269\u5230 85 \u5c42\uff0c\u65b0\u589e\u5927\u7f57\u4e4b\u540e\u7684\u4ed9\u541b/\u4ed9\u738b/\u4ed9\u5e1d/\u9053\u7956\u56db\u5927\u5883\uff08\u6bcf\u5883\u521d/\u4e2d/\u540e/\u5706\u6ee1\uff09\uff0c\u5c5e\u6027\u6cbf\u7528 1.5 \u500d\u8dc3\u5347\u3002\u8d5b\u5b63\u65b0\u589e\u4e24\u6761\u300c\u574a\u5e02\u4e92\u52a8\u300d\u6210\u5c31\uff0830 / 120 \u6b21\uff09\uff0c\u8d5b\u5b63\u6d3b\u52a8\u65b0\u589e\u574a\u5e02\u4ea7\u51fa\u500d\u7387\uff1b\u5730\u56fe\u8be6\u60c5\u9762\u677f\u6309\u56fe\u6570\u81ea\u9002\u5e94\u884c\u6570\uff0c\u672b\u4f4d\u65b0\u589e\u300c\u529f\u80fd\u300d\u6807\u7b7e"),
    ('V1.06', "\u4fee\u590d\uff1a\u8bfb\u6863\u540e\u8d5b\u5b63\u540d\u79f0\u4e22\u5931\uff08\u8d5b\u5b63\u9762\u677f\u6807\u9898\u4e0e\u5730\u56fe\u63d0\u793a\u7a7a\u767d\uff09\uff1b\u8bbe\u7f6e\u91cc\u7684\u80cc\u666f\u97f3\u4e50\u3001\u81ea\u52a8\u670d\u4e39\u3001"
     "\u6247\u5f62\u89c6\u91ce\u4e09\u9879\u73b0\u5728\u771f\u6b63\u968f\u5b58\u6863\u4fdd\u7559\u3002\u65b0\u589e\u5e95\u90e8\u52a8\u4f5c\u6761\uff08\u5c4f\u5e55\u6309\u94ae\uff09\uff1a\u6dec\u4f53\u3001\u70bc\u4e39\u3001\u670d\u4e39\u3001\u6302\u673a\u3001\u6682\u505c\u3001"
     "\u4e00\u952e\u5206\u89e3\u5f31\u88c5\uff0c\u968f\u624b\u53ef\u70b9\u3001\u4e0d\u5fc5\u8bb0\u5feb\u6377\u952e\uff1b\u300c\u5206\u89e3\u5f31\u88c5\u300d\u628a\u5df2\u9274\u5b9a\u4e14\u4e0d\u5982\u5f53\u524d\u540c\u90e8\u4f4d\u88c5\u5907\u7684\u80cc\u5305\u8d27\u76f4\u63a5\u6362\u4e39\u5143\u3002"
     "\u754c\u9762\u63d0\u793a\u4e0e\u7f13\u5b58\u5fae\u4f18\u5316\uff0c\u5e27\u7387\u6301\u5e73"),
    ('V1.05', "\u8d85\u5927\u7248\u672c\uff1a\u5730\u56fe\u6269\u5230 56 \u5f20\uff08\u65b0\u589e 38 \u5f20\uff0c\u6bcf\u56fe\u4e13\u5c5e\u4e39\u836f\u4e0e\u5996\u517d\uff0c\u95e8\u69db\u9010\u5f20 1.28 \u500d\u9012\u589e\uff0c\u65b0\u4e39\u968f\u56fe\u7ea7\u589e\u5f3a\uff09\uff0c\u5171 43 \u79cd\u4e39\uff1b\u7075\u5ba0\u6269\u5230 14 \u53ea\uff08\u767d\u6cfd/\u9752\u9e3e/\u706b\u51e4/\u96f7\u9e70/\u51b0\u87fe/\u9e92\u9e9f/\u9955\u992e/\u91d1\u87fe/\u7384\u72d0/\u8d64\u9f99/\u767d\u9e64\uff0c\u52a0\u653b\u9632\u8840\u66b4\u5438\u4f24\uff09\uff1b\u5883\u754c\u5ef6\u4f38\u5230\u592a\u4e59\u91d1\u4ed9\u3001\u5927\u7f57\u91d1\u4ed9\u5171 69 \u5c42\uff0c17 \u5c42\u540e\u5c5e\u6027\u6bcf\u7ea7 1.5 \u500d\u8dc3\u5347\uff1b\u65b0\u589e\u9274\u5b9a\u53f0\uff08Y \u952e / \u53f3\u4fa7\u300c\u9274\u5b9a\u300d\uff09\uff1a56 \u6761\u8bcd\u6761\u6c60\uff0c\u9274\u5b9d\u6309\u54c1\u8d28\u6d17 1~4 \u6761\u8bcd\u6761\uff0c\u53ef\u9010\u4ef6\u6216\u4e00\u952e\u9274\u5b9a\uff1b\u65b0\u589e\u6c38\u4e45\u6210\u5c31 10 \u6761\u4e0e\u6bcf\u65e5\u4efb\u52a1 4 \u6761\uff08\u6309\u5317\u4eac\u65e5\u671f\u6bcf\u65e5 0 \u70b9\u91cd\u7f6e\uff0c\u5b8c\u6210\u5f39 MC \u65b9\u6846\u5e76\u81ea\u52a8\u53d1\u5956\uff09\uff1b\u8d5b\u5b63\u6210\u5c31\u6269\u5230 10 \u6761\uff1b\u901a\u5929\u5854\u5173\u95ed\u6302\u673a\uff08\u5854\u5185\u4e0d\u80fd\u5f00\u6302\u673a\u6c60\uff0c\u81ea\u52a8\u6302\u673a\u4e5f\u4e0d\u89e6\u53d1\uff09\uff0c\u5854\u5185\u5c42\u6570\u5b9e\u65f6\u5b58\u76d8\u53ef\u7eed\u722c\uff1b\u5220\u9664\u529f\u80fd\u56fe\uff08F1 \u9762\u677f\u4e0e\u6309\u94ae\u4e00\u5e76\u79fb\u9664\uff09\uff1b\u5730\u56fe\u8be6\u60c5\u6539\u4e09\u5217\u5c55\u793a 56 \u56fe"),
    ('V0.95', "\u65b0\u589e\u5730\u56fe\u5efa\u7b51\u4e92\u52a8\uff08F \u952e\uff09\uff1a\u8d70\u8fd1\u5efa\u7b51\u5934\u9876\u4f1a\u6d6e\u51fa\u300cF \u52a8\u4f5c\u300d\u63d0\u793a\uff0c\u6309 F \u751f\u6548\u2014\u2014\u6302\u673a\u6c60\u5f00\u5173\u6302\u673a\u3001\u4e39\u623f\u7194\u4e39\u3001\u836f\u5703\u91c7\u6458\u968f\u673a\u4e39\u836f\uff0845 \u79d2\u4e00\u6b21\uff09\u3001\u708e\u6c60\u82b1 30 \u4e39\u5143\u6c38\u4e45\u6dec\u4f53 +0.1%%\uff0820 \u79d2\u4e00\u6b21\uff09\u3001\u8bd5\u70bc\u53f0\u53ec\u6765 3 \u53ea\u8bd5\u70bc\u5080\uff0830 \u79d2\u4e00\u6b21\uff09\u3001\u4e3b\u6bbf/\u89c2/\u5be8\u6253\u5750\u56de 35%% \u6c14\u8840\uff0825 \u79d2\u4e00\u6b21\uff0c\u5e26\u7eff\u8272\u52a0\u8840\u5f39\u5e55\uff09\u3001\u796d\u575b\u5f00\u8d5b\u5b63\u3001\u5b9d\u9601\u7528 100 \u8d5b\u5b63\u70b9\u6570\u6362\u7834\u5883\u4e39\u3001\u4f20\u9001\u9635\u5f00\u5730\u56fe\u3001\u901a\u5929\u5854\u4e0e\u767b\u5854\u53f0\u76f4\u63a5\u767b\u5854\uff1b\u539f F \u81ea\u52a8\u670d\u4e39\u6539\u4e3a\u53ea\u5728\u8bbe\u7f6e\u9762\u677f\u91cc\u5207\u6362"),
    ('V0.94', "\u65b0\u589e\u4e3b\u89d2\u6c14\u8840\u5f39\u5e55\uff1a\u88ab\u51fb\u65f6\u5934\u9876\u5f39\u51fa\u7ea2\u8272\u6263\u8840\u6570\u5b57\uff0c\u5438\u8840/\u56de\u8840\u65f6\u5f39\u51fa\u7eff\u8272\u52a0\u8840\u6570\u5b57\uff08\u52a0\u8840\u6570\u503c\u81ea\u52a8\u5408\u5e76\uff0c\u4e0d\u4f1a\u7cca\u5c4f\uff09\uff1b\u65b0\u589e\u4efb\u52a1\u4e0e\u6218\u7ee9\u7cfb\u7edf\uff08J \u952e\u6216\u53f3\u4fa7\u300c\u4efb\u52a1\u300d\u6309\u94ae\uff09\uff0c\u5171 11 \u6761\u4efb\u52a1\u6309\u8fdb\u5ea6\u81ea\u52a8\u5b8c\u6210\uff0c\u8fbe\u6210\u65f6\u53f3\u4e0a\u89d2\u5f39\u51fa\u4eff MC \u6210\u5c31\u957f\u65b9\u5f62\u63d0\u793a\u6846\uff0c\u4ece\u5c4f\u5e55\u53f3\u4fa7\u6ed1\u5165\u3001\u505c\u7559\u540e\u6de1\u51fa\uff0c\u591a\u6761\u81ea\u52a8\u5411\u4e0b\u6392\u961f\uff1b\u4efb\u52a1\u5956\u52b1\u81ea\u52a8\u53d1\u653e\uff08\u4e39\u5143/\u4e39\u836f\uff09\uff0c\u8fdb\u5ea6\u4e0e\u5b8c\u6210\u72b6\u6001\u968f\u5b58\u6863\u4fdd\u7559\uff1b\u65b0\u589e\u4e3b\u89d2\u8be6\u60c5\u9762\u677f\uff08O \u952e\u6216\u53f3\u4fa7\u300c\u89d2\u8272\u300d\u6309\u94ae\uff09\uff0c\u4e00\u5c4f\u770b\u5168\u5883\u754c/\u6218\u529b/\u4fee\u4e3a\u4e0e\u6c14\u8840\u8fdb\u5ea6\u6761\u3001\u653b\u9632\u66b4\u51fb\u5438\u8840\u4f24\u5bb3\u3001\u6dec\u4f53\u4e0e\u8d5b\u5b63\u52a0\u6210\u3001\u7ecf\u8109\u6bd2\u3001\u6240\u5728\u5730\u56fe\u4e0e\u8d5b\u5b63\u3001\u7075\u5ba0\u52a0\u6210\u3001\u516d\u4ef6\u88c5\u5907\u8bcd\u6761\u660e\u7ec6\u3001\u4e39\u836f\u56ca\u3001\u526f\u672c\u56fe\u9274\u4e0e\u6218\u7ee9\uff0c\u6570\u503c\u5b9e\u65f6\u5237\u65b0"),
    ('V0.93', "\u6e90\u7801\u6539\u4e3a\u7eaf ASCII \u5b58\u50a8\uff08\u5168\u90e8\u4e2d\u6587\u4ee5 \\u \u8f6c\u4e49\u5199\u5165\uff09\uff0c\u5f7b\u5e95\u514d\u75ab\u7f16\u8f91\u5668\u6309 ANSI/GBK \u53e6\u5b58\u540e\u62a5 Non-UTF-8 \u8d77\u4e0d\u6765\uff1b\u6e38\u620f\u5185\u6587\u5b57\u4e0e\u73a9\u6cd5\u8868\u73b0\u5b8c\u5168\u4e0d\u53d8"),
    ('V0.92', "\u602a\u7269\u6539\u4e3a\u53ea\u5728\u5237\u65b0\u8303\u56f4\uff08\u5996\u6c14\u6cc9 700 \u7801\u5185\uff09\u624d\u5237\uff0c\u8d70\u8fdc\u4e0d\u518d\u51ed\u7a7a\u5192\u602a\uff1b\u5927\u6570\u5355\u4f4d\u5ef6\u4f38\u4e07\u00b7\u4ebf\u00b7\u5146\u00b7\u4eac\u00b7\u5793\u00b7\u79ed\u00b7\u7a70\u00b7\u6c9f\u00b7\u6da7\u00b7\u6b63\u00b7\u8f7d\uff1b\u65b0\u589e\u5c5e\u6027\u4e39\u300c\u6dec\u4f53\u4e39\u300d\uff08\u670d\u540e\u6c38\u4e45\u57fa\u7840\u5c5e\u6027 +0.5%%\uff0c\u9ad8\u9636\u56fe\u4e0e BOSS \u6389\u843d\uff09\uff1b\u6302\u673a\u6536\u76ca\u6309\u5730\u56fe\u7b49\u7ea7\u9012\u589e\uff0c\u6bcf\u9ad8\u4e00\u7ea7\u6bcf 5 \u79d2 +0.01%%"),
    ('V0.91', "\u5927\u66f4\u65b0\uff1a\u65b0\u589e\u8d5b\u5b63\u9650\u5b9a\u5730\u56fe\uff08\u9752\u6728\u7075\u589f/\u8d64\u708e\u7194\u7a9f/\u91d1\u6208\u53e4\u6218\u573a/\u7384\u6c34\u5bd2\u6e0a/\u9ec4\u571f\u9675\uff0c\u6309\u5f53\u524d\u8d5b\u5b63\u5f00\u653e\uff0c\u6362\u5b63\u81ea\u52a8\u8f6e\u6362\uff0c\u8fdb\u56fe\u5224\u5b9a\u6218\u529b+\u8d5b\u5b63\u53cc\u91cd\u95e8\u69db\uff09\uff1b\u8d5b\u5b63\u6d3b\u52a8\u4e0e\u6210\u5c31\u6269\u5145\u5230 7 \u6761\uff08\u9650\u5b9a\u56fe\u65a9\u5996\u3001\u9650\u5b9a\u56fe\u9547 BOSS\uff09\uff1b\u65b0\u589e\u8bbe\u7f6e\u9762\u677f\uff08\u80cc\u666f\u97f3\u4e50/\u81ea\u52a8\u670d\u4e39/\u6247\u5f62\u89c6\u91ce\uff0c\u539f B \u952e\u53d6\u6d88\uff09\uff1b\u4e3b\u754c\u9762\u53f3\u4fa7\u65b0\u589e\u5c4f\u5e55\u6309\u94ae\u680f\uff08\u80cc\u5305/\u88c5\u5907/\u4e39\u56fe/\u5730\u56fe/\u8d5b\u5b63/\u7075\u5ba0/\u79d8\u5883/\u901a\u5929\u5854/\u8bbe\u7f6e/\u529f\u80fd\u56fe\uff09\uff0c\u4e0d\u518d\u5806\u5feb\u6377\u952e\uff1b\u901a\u5929\u5854\u6539\u4e3a\u72ec\u7acb\u5730\u56fe\uff08\u5854\u56fe\u4e0d\u51fa\u91ce\u602a\uff0c\u53ea\u51fa\u5854\u536b\uff0cV \u5165\u53e3\u81ea\u52a8\u4f20\u9001\uff09\uff1b\u5730\u56fe\u8fb9\u754c\u52a0\u6697\u8272\u906e\u7f69\u4e0e\u91d1\u8272\u754c\u6869\uff0c\u51fa\u754c\u4e00\u773c\u53ef\u8fa8\uff1b\u6302\u673a\u6dec\u4f53\u4ece\u6bcf 5 \u79d2 +2% \u4e0b\u8c03\u5230 +0.02%\uff1b\u65b0\u589e\u88c5\u5907\u9274\u5b9a\uff08\u6389\u843d\u4e3a\u672a\u9274\u5b9a\uff0c\u82b1\u4e39\u5143\u5f00\u5149\u624d\u53ef\u4f69\u6234\uff0c\u6709\u6982\u7387\u63d0\u54c1/\u52a0\u8bcd\u6761\uff09\uff1b\u7075\u5ba0\u6539\u4e3a\u81ea\u5df1\u6251\u5411\u6700\u8fd1\u7684\u5996\u7269\u6495\u54ac\uff1b60 \u79d2\u4e0d\u52a8\u952e\u9f20\u81ea\u52a8\u8fdb\u6302\u673a\uff1b\u6218\u529b/\u6c14\u8840/\u4e39\u5143/\u4f24\u5bb3\u7b49\u5927\u6570\u6539\u7528\u4e07\u3001\u4ebf\u3001\u5146\u663e\u793a\uff1b\u79d8\u5883\u7cbe\u82f1\u4e0d\u518d\u8bef\u8bb0\u901a\u5929\u5854\u5c42\u6570\uff1b\u5c5e\u6027\u7ed3\u7b97\u52a0\u7f13\u5b58"),
    ('V0.81', "\u5927\u66f4\u65b0\uff1a\u5b58\u6863\u6539\u4e3a\u52a0\u5bc6\u5b58\u50a8\uff08DJ1 \u5bc6\u7801\u6d41 + CRC \u6821\u9a8c\uff0c\u65e7\u660e\u6587\u81ea\u52a8\u517c\u5bb9\uff09\uff1b\u6302\u673a\u6c60\u642c\u5230\u5730\u56fe\u5de6\u4e0b\u89d2\u8fdc\u79bb\u5996\u6c14\u6cc9\uff1b\u65b0\u589e\u8d5b\u5b63\u7cfb\u7edf\uff0830 \u5929\u4e00\u5b63\uff0c\u8d5b\u5b63\u70b9\u6570\u6362\u5168\u5c5e\u6027\u52a0\u6210 + 5 \u6761\u8d5b\u5b63\u6210\u5c31\uff09\uff1b\u65b0\u589e\u79d8\u5883\u526f\u672c\uff08\u4e09\u6ce2\u7cbe\u82f1 + \u79d8\u4e3b\uff0c\u901a\u5173\u5f97\u5b9d\u5668\u4e0e\u7075\u5ba0\uff09\uff1b\u65b0\u589e\u7075\u5ba0\u7cfb\u7edf\uff08\u7075\u72d0/\u7384\u9f9f/\u8d64\u96c0\uff0c\u968f\u884c\u52a9\u6218\u3001\u53ef\u5347\u5230 20 \u7ea7\uff09\uff1b\u65b0\u589e\u901a\u5929\u5854\uff08\u65e0\u5c3d\u5c42\u6570\u3001\u6bcf 5 \u5c42\u5956\u52b1\uff0c\u6700\u9ad8\u5c42\u5b58\u6863\uff09\uff1b\u4fee\u6389\u843d\u7269\u8d8a\u754c\u5750\u6807\u5d29\u6e83"),
    ('V0.71', "\u65b0\u589e BOSS \u9996\u6740\u8fdb\u5ea6\uff1a\u6bcf\u5f20\u5730\u56fe\u7684 BOSS \u9996\u6b21\u51fb\u6740\u7ed9\u4e00\u6b21\u6027\u5956\u52b1\uff08\u4e39\u5143 +40\u3001\u540c\u7ea7\u4e39\u836f \u00d73\uff09\uff0cK \u5730\u56fe\u8be6\u60c5\u91cc\u8be5\u56fe\u540d\u79f0\u524d\u6253 \u2605 \u5e76\u8ba1\u5165\u5b58\u6863\uff1b\u5996\u6c14\u6cc9\u4e0e\u540c\u4fee\u8eab\u5f71\u6539\u4e3a\u4f4d\u79fb\u6216\u6570\u636e\u53d8\u5316\u624d\u5199\u5750\u6807\uff0c\u51cf\u5c11\u6bcf\u5e27 canvas \u8c03\u7528"),
    ('V0.70', "\u6218\u529b\u8868\u91cd\u6392\uff1a\u56fe\u95e8\u69db\u6309\u5403\u4e39\u6218\u529b\u516c\u5f0f\u6362\u7b97\uff0c\u6bcf\u5f20\u56fe\u662f\u4e0a\u4e00\u5f20\u7684 1.6 \u500d\uff08\u843d\u5728 1.2~3 \u500d\u533a\u95f4\uff09\uff0c0/1200/3000/4800/7700/12300/19700/31500/5\u4e07/8\u4e07/12.8\u4e07/20.5\u4e07\uff1b\u540c\u56fe\u5c0f\u602a\u8840\u91cf\u4e0e\u653b\u51fb\u6309\u540c\u4e00\u6bd4\u4f8b\u91cd\u914d\uff0cK \u9762\u677f\u663e\u793a\u5dee\u8ddd"),
    ('V0.69', "\u5927\u66f4\u65b0\uff1a\u5730\u56fe\u6269\u5230 12 \u5f20\uff08\u9752\u4e91\u5c71\u2026\u4e5d\u9704\u53f0\uff0c\u5404\u6709\u72ec\u7acb\u914d\u8272\u573a\u666f\u3001\u5efa\u7b51\u3001\u5c0f\u602a\u4e0e BOSS\uff0c\u95e8\u69db 0~17 \u4e07\u6218\u529b\uff09\uff0c1/2/3 \u6362\u56fe\u5e9f\u9664\u6539\u4e3a K \u952e\u5730\u56fe\u8be6\u60c5\uff08\u70b9\u884c\u4f20\u9001\uff09\uff1b\u5b58\u6863\u72ec\u7acb\u5230 danjie_save.json\uff08\u5883\u754c/\u4fee\u4e3a/\u4e39\u836f/\u88c5\u5907/\u4e39\u5143/\u6218\u7ee9/\u6240\u5728\u56fe/\u6dec\u4f53\uff0c\u6bcf 8 \u79d2\u4e0e\u9000\u51fa\u5199\u76d8\uff09\uff1b\u63a5\u5165\u540c\u4e16\u754c\u8054\u673a\uff0c\u540c\u56fe\u53ef\u89c1\u540c\u4fee\u84dd\u5f71\uff1b\u52a0\u5165\u81ea\u52a8\u751f\u6210\u7684\u80cc\u666f\u97f3\u4e50\uff08B \u952e\u5f00\u5173\uff09\uff1b\u6302\u673a\u6c60\u6539\u4e3a\u6bcf 5 \u79d2\u57fa\u7840\u5c5e\u6027 +2%\uff1b\u65b0\u589e F1 \u529f\u80fd\u56fe\uff1b\u4fee\u300c\u68c0\u6d4b\u66f4\u65b0\u300d\u4e0b\u8f7d\u7f3a UA/Accept \u5934\u5bfc\u81f4\u8bef\u62a5\u4e0b\u8f7d\u5185\u5bb9\u5f02\u5e38"),
    ('V0.58', "\u65b0\u589e\u7a7a\u683c\u6682\u505c\uff1bG \u952e\u6253\u5f00\u4e39\u56fe\uff08\u6302\u673a\u6539 H\u3001\u670d\u4e39\u6539 Z\uff09\uff1b\u4e09\u5f20\u5730\u56fe\u5404\u6709\u72ec\u7acb\u573a\u666f\u4e0e\u5efa\u7b51\uff08\u5c4b\u810a/\u95e8/\u540d\u724c\uff09\uff0c\u5c0f\u602a\u6539\u4e3a\u4ece\u5730\u56fe\u5355\u4e00\u5996\u6c14\u6cc9\u6210\u6279\u6d8c\u51fa\u540e\u6cc9\u773c\u9690\u53bb\uff0c\u4e09\u56fe\u5404\u81ea\u5237\u65b0\u8282\u594f\uff1b\u4fee\u6362\u56fe\u540e\u65e7\u5237\u65b0\u8ba1\u65f6\u5bfc\u81f4\u7684\u9519\u4f4d\u5237\u602a"),
    ('V0.57', "\u4e39\u56fe\u589e\u5f3a\uff1a\u6807\u51fa\u5efa\u7b51\u3001\u6302\u673a\u6c60\u4e0e BOSS\uff0c\u5e76\u5217\u51fa\u4e09\u5f20\u5730\u56fe\u7684\u6218\u529b\u95e8\u69db\u4e0e\u6240\u5728\uff1b\u80cc\u5305\u4e0e\u88c5\u5907\u9762\u677f\u4e92\u65a5\u3001\u80cc\u5305\u6570\u503c\u5b9e\u65f6\u5237\u65b0\uff1b\u5efa\u7b51\u5750\u6807\u6539\u4e3a\u4f4d\u79fb\u53d8\u5316\u624d\u91cd\u7b97"),
    ('V0.56', "\u65b0\u589e\u4e09\u5f20\u5730\u56fe\uff08\u9752\u4e91\u5c71/\u9ed1\u98ce\u8c37/\u711a\u5bc2\u539f\uff0c\u5404\u5e26\u5efa\u7b51\u4e0e\u6218\u529b\u95e8\u69db 0\u00b71200\u00b73000\uff09\uff0c\u5c0f\u602a\u4e0e BOSS \u53ea\u5728\u56fa\u5b9a\u70b9\u5237\u65b0\uff1bE \u952e\u80cc\u5305\uff08\u4e39\u836f+\u88c5\u5907\u53ef\u70b9\u51fb\u4f69\u6234\uff09\uff0cG \u952e\u6302\u673a\u6c60\u6302\u673a\u5f97\u4e39\u4e0e\u4e39\u5143"),
    ('V0.46', "\u88c5\u5907\u6539\u4e3a\u4f20\u5947\u516d\u90e8\u4f4d\uff08\u6b66/\u8863/\u76d4/\u94fe/\u956f/\u6212\uff09\uff0c\u5e26\u54c1\u8d28\u3001\u5f3a\u5316 +15\u3001\u968f\u673a\u8bcd\u6761\u4e0e\u5957\u88c5\u52a0\u6210\uff1b\u65b0\u589e\u6218\u529b\u7cfb\u7edf\u4e0e\u4e39\u5143\uff0c\u4e39\u5143\u7528\u4e8e\u5f3a\u5316\uff0cT \u952e\u5f00\u88c5\u5907\u6218\u529b\u9762\u677f"),
    ('V0.36', "\u65b0\u589e\u7194\u4e39\uff1aQ \u952e\u628a\u540c\u540d\u4e39\u836f 3 \u9897\u5408\u6210\u4e0a\u4e00\u7ea7\uff1b\u670d\u4e39\u6d6e\u5b57\u6539\u4e3a\u8ddf\u968f\u4e3b\u89d2\uff1b\u5996\u602a\u8840\u6761\u4e0e\u56fe\u5c42\u63d0\u5347\u6539\u4e3a\u6309\u9700"),
    ('V0.35', "\u65b0\u589e\u8fde\u65a9\u7cfb\u7edf\uff1a\u8fde\u6740\u53e0\u653b\u4e0e\u989d\u5916\u4e39\u706b\uff0c\u65ad\u8fde\u6e05\u96f6\uff1b\u4fee\u65e5\u5fd7\u9762\u677f\u957f\u6587\u672c\u6ea2\u51fa\uff1bHUD \u6570\u503c\u4e0e\u5750\u6807\u6539\u4e3a\u53d8\u5316\u624d\u5199"),
    ('V0.34', "\u65b0\u589e\u4e39\u706b\u6012\u6c14\u4e0e\u300c\u711a\u9b44\u300d\u6247\u5f62\u7206\u53d1\uff08E \u952e\uff09\uff1bHUD \u6587\u672c\u4e0e\u7f51\u683c\u6539\u4e3a\u53d8\u5316\u624d\u91cd\u7ed8\uff0c\u5e27\u7387\u63d0\u5347"),
    ('V0.33', "\u65b0\u589e\u4e91\u7aef\u68c0\u6d4b\u66f4\u65b0\uff1a\u4e3b\u754c\u9762\u4e00\u952e\u68c0\u6d4b\u4e91\u7aef\u7248\u672c\uff0c\u53d1\u73b0\u65b0\u7248\u672c\u81ea\u52a8\u4e0b\u8f7d\u8986\u76d6\u5e76\u91cd\u542f"),
    ('V0.32', "\u4e39\u56fe\u6539\u4e3a\u4ee5\u4e3b\u89d2\u4e3a\u4e2d\u5fc3\u7684\u5c40\u90e8\u89c6\u91ce\uff08\u7f29\u653e 1600 \u4e16\u754c\u5355\u4f4d\uff09\uff0c\u8d85\u51fa\u9762\u677f\u7684\u5996\u602a/\u6389\u843d\u81ea\u52a8\u9690\u85cf"),
    ('V0.31', "\u4e39\u56fe\u9762\u677f\u5c45\u4e2d\u91cd\u6392\u3001\u56fe\u4f8b\u6536\u8fdb\u9762\u677f\uff1b\u4e3b\u754c\u9762\u65b0\u589e\u66f4\u65b0\u65e5\u5fd7\u9875"),
    ('V0.3', "\u4e3b\u754c\u9762 + 3200\u00d72400 \u5927\u5730\u56fe\u955c\u5934\u6052\u5c45\u4e2d + M \u952e\u4e39\u56fe + \u6b7b\u4ea1\u539f\u5730\u590d\u6d3b\u3001\u5f7b\u5e95\u53bb\u9664\u5b58\u6863"),
    ('V0.2', "\u6539\u5199\u4e3a tkinter \u5355\u6587\u4ef6\u7248\uff0c\u6d77\u9f9f\u7f16\u8f91\u5668\u81ea\u5e26 Python \u53ef\u76f4\u63a5\u8fd0\u884c"),
    ('V0.1', "Pygame \u539f\u578b\uff1a\u6253\u602a\u7206\u4e39\u3001\u4e39\u6bd2/\u8010\u836f\u3001\u7834\u5883"),
]

REALM = ["\u7ec3\u6c14\u4e00\u5c42", "\u7ec3\u6c14\u4e8c\u5c42", "\u7ec3\u6c14\u4e09\u5c42", "\u7ec3\u6c14\u56db\u5c42", "\u7ec3\u6c14\u4e94\u5c42",
         "\u7ec3\u6c14\u516d\u5c42", "\u7ec3\u6c14\u4e03\u5c42", "\u7ec3\u6c14\u516b\u5c42", "\u7ec3\u6c14\u4e5d\u5c42", "\u7b51\u57fa\u521d\u671f",
         "\u7b51\u57fa\u4e2d\u671f", "\u7b51\u57fa\u540e\u671f", "\u7b51\u57fa\u5706\u6ee1", "\u91d1\u4e39\u521d\u671f", "\u91d1\u4e39\u4e2d\u671f",
         "\u91d1\u4e39\u540e\u671f", "\u91d1\u4e39\u5706\u6ee1"]
REALM += ["\u5143\u5a74\u521d\u671f", "\u5143\u5a74\u4e2d\u671f", "\u5143\u5a74\u540e\u671f", "\u5143\u5a74\u5706\u6ee1", "\u5316\u795e\u521d\u671f", "\u5316\u795e\u4e2d\u671f",
          "\u5316\u795e\u540e\u671f", "\u5316\u795e\u5706\u6ee1", "\u70bc\u865a\u521d\u671f", "\u70bc\u865a\u4e2d\u671f", "\u70bc\u865a\u540e\u671f", "\u70bc\u865a\u5706\u6ee1",
          "\u5408\u4f53\u521d\u671f", "\u5408\u4f53\u4e2d\u671f", "\u5408\u4f53\u540e\u671f", "\u5408\u4f53\u5706\u6ee1", "\u5927\u4e58\u521d\u671f", "\u5927\u4e58\u4e2d\u671f",
          "\u5927\u4e58\u540e\u671f", "\u5927\u4e58\u5706\u6ee1", "\u6e21\u52ab\u521d\u671f", "\u6e21\u52ab\u4e2d\u671f", "\u6e21\u52ab\u540e\u671f", "\u6e21\u52ab\u98de\u5347"]
REALM += ["\u6563\u4ed9\u521d\u671f", "\u6563\u4ed9\u4e2d\u671f", "\u6563\u4ed9\u540e\u671f", "\u6563\u4ed9\u5706\u6ee1", "\u5730\u4ed9\u521d\u671f", "\u5730\u4ed9\u4e2d\u671f",
          "\u5730\u4ed9\u540e\u671f", "\u5730\u4ed9\u5706\u6ee1", "\u5929\u4ed9\u521d\u671f", "\u5929\u4ed9\u4e2d\u671f", "\u5929\u4ed9\u540e\u671f", "\u5929\u4ed9\u5706\u6ee1",
          "\u771f\u4ed9\u521d\u671f", "\u771f\u4ed9\u4e2d\u671f", "\u771f\u4ed9\u540e\u671f", "\u771f\u4ed9\u5706\u6ee1", "\u91d1\u4ed9\u521d\u671f", "\u91d1\u4ed9\u4e2d\u671f",
          "\u91d1\u4ed9\u540e\u671f", "\u91d1\u4ed9\u5706\u6ee1", "\u592a\u4e59\u521d\u671f", "\u592a\u4e59\u4e2d\u671f", "\u592a\u4e59\u540e\u671f", "\u592a\u4e59\u5706\u6ee1",
          "\u5927\u7f57\u521d\u671f", "\u5927\u7f57\u4e2d\u671f", "\u5927\u7f57\u540e\u671f", "\u5927\u7f57\u91d1\u4ed9"]
REALM += ["\u4ed9\u541b\u521d\u671f", "\u4ed9\u541b\u4e2d\u671f", "\u4ed9\u541b\u540e\u671f", "\u4ed9\u541b\u5706\u6ee1", "\u4ed9\u738b\u521d\u671f", "\u4ed9\u738b\u4e2d\u671f",
          "\u4ed9\u738b\u540e\u671f", "\u4ed9\u738b\u5706\u6ee1", "\u4ed9\u5e1d\u521d\u671f", "\u4ed9\u5e1d\u4e2d\u671f", "\u4ed9\u5e1d\u540e\u671f", "\u4ed9\u5e1d\u5706\u6ee1",
          "\u9053\u7956\u521d\u671f", "\u9053\u7956\u4e2d\u671f", "\u9053\u7956\u540e\u671f", "\u9053\u7956\u5706\u6ee1"]
REALM += [
         "\u9e3f\u8499\u521d\u671f",
         "\u9e3f\u8499\u4e2d\u671f",
         "\u9e3f\u8499\u540e\u671f",
         "\u9e3f\u8499\u5706\u6ee1",
         "\u592a\u521d\u521d\u671f",
         "\u592a\u521d\u4e2d\u671f",
         "\u592a\u521d\u540e\u671f",
         "\u592a\u521d\u5706\u6ee1",
         "\u6df7\u6c8c\u521d\u671f",
         "\u6df7\u6c8c\u4e2d\u671f",
         "\u6df7\u6c8c\u540e\u671f",
         "\u6df7\u6c8c\u5706\u6ee1",
         "\u65e0\u6781\u521d\u671f",
         "\u65e0\u6781\u4e2d\u671f",
         "\u65e0\u6781\u540e\u671f",
         "\u65e0\u6781\u5706\u6ee1",
         "\u5143\u59cb\u521d\u671f",
         "\u5143\u59cb\u4e2d\u671f",
         "\u5143\u59cb\u540e\u671f",
         "\u5143\u59cb\u5706\u6ee1",
         "\u592a\u4e0a\u521d\u671f",
         "\u592a\u4e0a\u4e2d\u671f",
         "\u592a\u4e0a\u540e\u671f",
         "\u592a\u4e0a\u5706\u6ee1",
         "\u592a\u6e05\u521d\u671f",
         "\u592a\u6e05\u4e2d\u671f",
         "\u592a\u6e05\u540e\u671f",
         "\u592a\u6e05\u5706\u6ee1",
         "\u7389\u6e05\u521d\u671f",
         "\u7389\u6e05\u4e2d\u671f",
         "\u7389\u6e05\u540e\u671f",
         "\u7389\u6e05\u5706\u6ee1",
         "\u4e0a\u6e05\u521d\u671f",
         "\u4e0a\u6e05\u4e2d\u671f",
         "\u4e0a\u6e05\u540e\u671f",
         "\u4e0a\u6e05\u5706\u6ee1",
         "\u900d\u9065\u521d\u671f",
         "\u900d\u9065\u4e2d\u671f",
         "\u900d\u9065\u540e\u671f",
         "\u900d\u9065\u5706\u6ee1",
         "\u4e0d\u673d\u521d\u671f",
         "\u4e0d\u673d\u4e2d\u671f",
         "\u4e0d\u673d\u540e\u671f",
         "\u4e0d\u673d\u5706\u6ee1",
         "\u9020\u5316\u521d\u671f",
         "\u9020\u5316\u4e2d\u671f",
         "\u9020\u5316\u540e\u671f",
         "\u9020\u5316\u5706\u6ee1",
         "\u592a\u865a\u521d\u671f",
         "\u592a\u865a\u4e2d\u671f",
         "\u592a\u865a\u540e\u671f",
         "\u592a\u865a\u5706\u6ee1",
         "\u7d2b\u5e9c\u521d\u671f",
         "\u7d2b\u5e9c\u4e2d\u671f",
         "\u7d2b\u5e9c\u540e\u671f",
         "\u7d2b\u5e9c\u5706\u6ee1",
         "\u7384\u9ec4\u521d\u671f",
         "\u7384\u9ec4\u4e2d\u671f",
         "\u7384\u9ec4\u540e\u671f",
         "\u7384\u9ec4\u5706\u6ee1"]
REALM += [
         "\u6df7\u5143\u521d\u671f", "\u6df7\u5143\u4e2d\u671f", "\u6df7\u5143\u540e\u671f", "\u6df7\u5143\u5706\u6ee1", "\u592a\u6781\u521d\u671f", "\u592a\u6781\u4e2d\u671f", "\u592a\u6781\u540e\u671f", "\u592a\u6781\u5706\u6ee1", "\u4e24\u4eea\u521d\u671f", "\u4e24\u4eea\u4e2d\u671f", "\u4e24\u4eea\u540e\u671f", "\u4e24\u4eea\u5706\u6ee1", "\u56db\u8c61\u521d\u671f", "\u56db\u8c61\u4e2d\u671f", "\u56db\u8c61\u540e\u671f", "\u56db\u8c61\u5706\u6ee1", "\u4e94\u884c\u521d\u671f", "\u4e94\u884c\u4e2d\u671f", "\u4e94\u884c\u540e\u671f", "\u4e94\u884c\u5706\u6ee1", "\u4e03\u661f\u521d\u671f", "\u4e03\u661f\u4e2d\u671f", "\u4e03\u661f\u540e\u671f", "\u4e03\u661f\u5706\u6ee1", "\u516b\u5366\u521d\u671f", "\u516b\u5366\u4e2d\u671f", "\u516b\u5366\u540e\u671f", "\u516b\u5366\u5706\u6ee1", "\u4e5d\u5bab\u521d\u671f", "\u4e5d\u5bab\u4e2d\u671f", "\u4e5d\u5bab\u540e\u671f", "\u4e5d\u5bab\u5706\u6ee1", "\u5341\u65b9\u521d\u671f", "\u5341\u65b9\u4e2d\u671f", "\u5341\u65b9\u540e\u671f", "\u5341\u65b9\u5706\u6ee1", "\u4e09\u754c\u521d\u671f", "\u4e09\u754c\u4e2d\u671f", "\u4e09\u754c\u540e\u671f", "\u4e09\u754c\u5706\u6ee1", "\u516d\u9053\u521d\u671f", "\u516d\u9053\u4e2d\u671f", "\u516d\u9053\u540e\u671f", "\u516d\u9053\u5706\u6ee1", "\u4e7e\u5764\u521d\u671f", "\u4e7e\u5764\u4e2d\u671f", "\u4e7e\u5764\u540e\u671f", "\u4e7e\u5764\u5706\u6ee1", "\u9752\u83b2\u521d\u671f", "\u9752\u83b2\u4e2d\u671f", "\u9752\u83b2\u540e\u671f", "\u9752\u83b2\u5706\u6ee1", "\u91d1\u9619\u521d\u671f", "\u91d1\u9619\u4e2d\u671f", "\u91d1\u9619\u540e\u671f", "\u91d1\u9619\u5706\u6ee1", "\u7389\u865a\u521d\u671f", "\u7389\u865a\u4e2d\u671f", "\u7389\u865a\u540e\u671f", "\u7389\u865a\u5706\u6ee1", "\u7d2b\u9704\u521d\u671f", "\u7d2b\u9704\u4e2d\u671f", "\u7d2b\u9704\u540e\u671f", "\u7d2b\u9704\u5706\u6ee1", "\u5317\u51a5\u521d\u671f", "\u5317\u51a5\u4e2d\u671f", "\u5317\u51a5\u540e\u671f", "\u5317\u51a5\u5706\u6ee1", "\u6276\u6851\u521d\u671f", "\u6276\u6851\u4e2d\u671f", "\u6276\u6851\u540e\u671f", "\u6276\u6851\u5706\u6ee1", "\u6606\u4ed1\u521d\u671f", "\u6606\u4ed1\u4e2d\u671f", "\u6606\u4ed1\u540e\u671f", "\u6606\u4ed1\u5706\u6ee1"
         ]
RANK = ["\u4fee\u771f\u8005\u7b2c" + str(i + 1) + "\u9636" for i in range(520)]
_REALM_EXT = ["\u592a\u6e05", "\u7384\u5929", "\u7d2b\u5e9c", "\u6df7\u5143", "\u5927\u7f57", "\u7389\u6e05", "\u4e0a\u6e05", "\u592a\u4e0a"]
REALM += [_REALM_EXT[i % len(_REALM_EXT)] + "\u7b2c" + str(i // len(_REALM_EXT) + 1) + "\u91cd" for i in range(520 - len(REALM))]

PILLS = {
    "\u5f15\u6c14\u4e39": (15, 3, '#6ec878'),
    "\u805a\u6c14\u4e39": (42, 8, '#5aaaf0'),
    "\u51dd\u5143\u4e39": (110, 16, '#b478eb'),
    "\u6d17\u9ad3\u4e39": (0, -45, '#f5cd5f'),
    "\u7834\u5883\u4e39": (0, 10, '#f0825a'),
    "\u6dec\u4f53\u4e39": (0, 0, '#e8b84a'),
}
WUJI = "\u65e0\u6781\u9b54\u4e39"
SHEN_PILL = "\u6df7\u5143\u795e\u4e39"
PILLS[WUJI] = (0, 0, '#ff7ad9')
PILLS[SHEN_PILL] = (0, 0, '#c08ad0')
QUAL = [("\u51e1", '#cdcdcd', 1.0), ("\u7075", '#6ec878', 1.35),
        ("\u5b9d", '#5aaaf0', 1.85), ("\u4ed9", '#b478eb', 2.4), ("\u795e", '#eba050', 3.2),
        ("\u7cbe", '#7be0d8', 4.0), ("\u7384", '#9a7ad0', 4.9), ("\u5730", '#8aa8bc', 5.9),
        ("\u5929", '#f0d890', 7.1), ("\u5723", '#f0b070', 8.5), ("\u91d1", '#ffe28a', 10.2),
        ("\u9b42", '#c0a8f0', 12.2), ("\u51a5", '#7a6bb0', 14.5), ("\u6df7\u6c8c", '#ff7ad9', 17.2),
        ("\u795e\u8bdd", '#ffffff', 20.5)]
ENH_CAP = 100
ASC_CAP = 5

def safe_int(v, default=0, lo=0, hi=None):
    try:
        x = int(v)
    except Exception:
        return default
    if lo is not None:
        x = max(lo, x)
    if hi is not None:
        x = min(hi, x)
    return x

def safe_float(v, default=0.0, lo=None, hi=None):
    try:
        x = float(v)
    except Exception:
        return default
    if not math.isfinite(x):
        return default
    if lo is not None:
        x = max(lo, x)
    if hi is not None:
        x = min(hi, x)
    return x

def clean_str_list(vals, cap=64):
    out = []
    if isinstance(vals, list):
        for v in vals:
            sv = str(v)[:80]
            if sv and sv not in out:
                out.append(sv)
            if len(out) >= cap:
                break
    return out

def clean_count_map(obj, positive=False):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            x = safe_int(v, 0, 0)
            if not positive or x > 0:
                out[str(k)[:32]] = x
    return out

def clean_eq(it):
    if not isinstance(it, dict):
        return None
    for k, dft, lo, hi in (('q', 0, 0, len(QUAL) - 1), ('lv', 0, 0, ENH_CAP),
                           ('rt', 0, 0, ASC_CAP), ('slot', 0, 0, 5)):
        it[k] = safe_int(it.get(k, dft), dft, lo, hi)
    for k in ('atk', 'df', 'hp'):
        it[k] = safe_int(it.get(k, 0), 0, 0)
    for k in ('crit', 'drain', 'dmg'):
        it[k] = max(0.0, round(safe_float(it.get(k, 0)), 3))
    it['app'] = bool(it.get('app', False))
    valid = {x[0] for x in globals().get('AFFIX', [])} if 'AFFIX' in globals() else set()
    old_af = it.get('af') if isinstance(it.get('af'), list) else []
    old_g = it.get('afg') if isinstance(it.get('afg'), list) else []
    old_v = it.get('afv') if isinstance(it.get('afv'), list) else []
    keep_af, keep_g, keep_v = [], [], []
    for j, n in enumerate(old_af):
        if isinstance(n, str) and (not valid or n in valid):
            keep_af.append(n)
            keep_g.append(safe_int(old_g[j], 1, 1, 5) if j < len(old_g) else 1)
            keep_v.append(str(old_v[j])[:40] if j < len(old_v) and old_v[j] is not None else '')
    it['af'] = keep_af[:5]
    it['afg'] = keep_g[:5]
    it['afv'] = keep_v[:5]
    return it

def clean_ids(vals, cap):
    out = []
    if isinstance(vals, list):
        for v in vals:
            iv = safe_int(v, None, 0, cap - 1)
            if iv is not None and 0 <= iv < cap:
                out.append(iv)
    return sorted(set(out))
def affix_cap(q):
    return 2 + max(0, int(q))

ROMAN = ['I', 'II', 'III', 'IV', 'V']

MAPS = [
    {'name': "\u9752\u4e91\u5c71", 'req': 0, 'bg': '#20261f', 'grid': '#1c231b', 'dec': '#28312a',
     'bld': '#2b3a2c', 'edge': '#4d6b4a', 'mob': ("\u91ce\u72fc", '#96603e'), 'hp': 150, 'atk': 6,
     'spd': 96, 'boss': ("\u72fc\u738b", '#c08a4a'), 'pool': (1600, 1000), 'spawn_pt': (1900, 1000),
     'scene': 'tree', 'roof': '#3b4c37', 'door': '#151b14', 'ink': '#e6d49a',
     'pts': [(700, 600), (1500, 480), (2450, 720), (560, 1420), (1620, 1320), (2600, 1520),
             (820, 2050), (1820, 2120), (2720, 1960), (1180, 1860), (2280, 420), (420, 980)],
     'boss_pt': (2700, 400),
     'build': [(420, 760, 200, 140, "\u9752\u4e91\u89c2"), (980, 260, 180, 120, "\u4e39\u623f"),
               (1120, 800, 240, 160, "\u6302\u673a\u6c60"), (2520, 1180, 200, 140, "\u4f20\u9001\u9635"),
               (700, 1600, 200, 140, "\u836f\u5703")]},
    {'name': "\u9ed1\u98ce\u8c37", 'req': 1200, 'bg': '#1b1f26', 'grid': '#171b21', 'dec': '#232a33',
     'bld': '#262e38', 'edge': '#4a6376', 'mob': ("\u5c71\u9b48", '#80809e'), 'hp': 900, 'atk': 20,
     'spd': 118, 'boss': ("\u9b48\u541b", '#9a7ad0'), 'pool': (1600, 1200), 'spawn_pt': (1900, 1200),
     'scene': 'rock', 'roof': '#33414f', 'door': '#121820', 'ink': '#c8d8ea',
     'pts': [(520, 520), (1400, 620), (2380, 480), (3200 - 220, 1300), (1500, 1450),
             (900, 1900), (1900, 2050), (2700, 1900), (620, 1250), (2200, 1100),
             (1200, 900), (2500, 2200)],
     'boss_pt': (520, 420),
     'build': [(760, 300, 220, 150, "\u9ed1\u98ce\u5be8"), (1120, 1010, 240, 160, "\u6302\u673a\u6c60"),
               (2600, 700, 180, 120, "\u70bc\u5668\u574a"), (1000, 1600, 200, 140, "\u4f20\u9001\u9635"),
               (2300, 1500, 200, 140, "\u796d\u575b")]},
    {'name': "\u711a\u5bc2\u539f", 'req': 3000, 'bg': '#241a17', 'grid': '#1f1613', 'dec': '#33241f',
     'bld': '#3a2a22', 'edge': '#8a5232', 'mob': ("\u5996\u86df", '#56a892'), 'hp': 3500, 'atk': 52,
     'spd': 132, 'boss': ("\u86df\u7687", '#4fd0b0'), 'pool': (1600, 1500), 'spawn_pt': (1900, 1500),
     'scene': 'lava', 'roof': '#4e3325', 'door': '#1b1109', 'ink': '#f0c090',
     'pts': [(600, 600), (1500, 500), (2400, 600), (700, 1400), (1600, 1350),
             (2500, 1350), (600, 2100), (1700, 2050), (2600, 2050), (1100, 1800),
             (2100, 900), (300, 1000)],
     'boss_pt': (2700, 2000),
     'build': [(300, 300, 220, 150, "\u711a\u5929\u6bbf"), (1120, 1320, 240, 160, "\u6302\u673a\u6c60"),
               (2400, 300, 200, 140, "\u708e\u6c60"), (900, 2100, 200, 140, "\u4f20\u9001\u9635"),
               (2600, 1100, 200, 140, "\u8bd5\u70bc\u53f0")]},
]
EXTRA = [
    ("\u78a7\u843d\u6f6d", 4800, 6000, 80, 138, "\u6c34\u5080", '#5a9eae', "\u6f6d\u4e3b", '#8ee0e8', 'water',
     '#16232a', '#121d23', '#1d2c33', '#233741', '#2c4650', '#7fb0c0', '#0d1519', '#cfe8ee', "\u78a7\u843d\u5bab"),
    ("\u9ec4\u6cc9\u6e21", 7700, 10000, 120, 142, "\u6e21\u9b42", '#8a7fbb', "\u51a5\u821f", '#c0a8f0', 'rock',
     '#1c1a26', '#171520', '#25222f', '#2b2839', '#343050', '#8f7fc0', '#12101a', '#d8ccf0', "\u671b\u4e61\u53f0"),
    ("\u82cd\u68a7\u6797", 12300, 17000, 175, 146, "\u6728\u9b45", '#5f9e63', "\u68a7\u738b", '#a8e08a', 'tree',
     '#1b2418', '#16200f', '#243020', '#2a3a24', '#354a2c', '#7fae70', '#101a0e', '#d6ecc0', "\u82cd\u68a7\u7960"),
    ("\u7384\u94c1\u77ff\u8109", 19700, 28000, 250, 150, "\u94c1\u7532\u866b", '#8e8e96', "\u77ff\u4e3b", '#d0d0d8', 'rock',
     '#1d1f22', '#181a1d', '#262a2e', '#2e3338', '#3a4046', '#9aa0a8', '#101214', '#e0e4e8', "\u7384\u94c1\u7089"),
    ("\u843d\u971e\u5173", 31500, 46000, 350, 154, "\u5173\u5352", '#c07a4a', "\u971e\u5c06", '#f0b070', 'lava',
     '#2a1c18', '#241614', '#33241f', '#3d2a22', '#4e3527', '#c07a4a', '#16100c', '#f0c8a0', "\u843d\u971e\u57ce"),
    ("\u767d\u9aa8\u6d1e", 50000, 76000, 480, 158, "\u9aa8\u5352", '#c8c2b0', "\u9aa8\u7687", '#f0ead0', 'rock',
     '#20201d', '#1b1b18', '#2a2a26', '#32322d', '#42423a', '#b0ac9a', '#12120f', '#ece6d2', "\u767d\u9aa8\u6bbf"),
    ("\u5929\u589f", 80000, 125000, 660, 162, "\u589f\u5f71", '#7a6bb0', "\u589f\u4e3b", '#b09cf0', 'lava',
     '#221a2e', '#1c1526', '#2c2238', '#362a46', '#463660', '#9a86d0', '#140f1c', '#d8c8f8', "\u5929\u589f\u53f0"),
    ("\u5e7d\u90fd", 128000, 200000, 900, 166, "\u5e7d\u5352", '#4e7a8a', "\u5e7d\u5e1d", '#7ad0e0', 'water',
     '#141c22', '#101820', '#1c2830', '#243440', '#2e4550', '#5e94a8', '#0b1216', '#a8dce8', "\u5e7d\u90fd\u5bab"),
    ("\u4e5d\u9704\u53f0", 205000, 320000, 1250, 170, "\u96f7\u7075", '#c8b04a', "\u96f7\u5c0a", '#ffe28a', 'lava',
     '#241f14', '#1e1a10', '#2e2818', '#3a3220', '#4c4028', '#c8b04a', '#15120a', '#f8e8b0', "\u4e5d\u9704\u6bbf"),
]
for _e in EXTRA:
    MAPS.append({'name': _e[0], 'req': _e[1], 'hp': _e[2], 'atk': _e[3], 'spd': _e[4],
                 'mob': (_e[5], _e[6]), 'boss': (_e[7], _e[8]), 'scene': _e[9],
                 'bg': _e[10], 'grid': _e[11], 'dec': _e[12], 'bld': _e[13],
                 'roof': _e[14], 'edge': _e[15], 'door': _e[16], 'ink': _e[17],
                 'pool': (1600, 1200), 'spawn_pt': (1900, 1200), 'boss_pt': (2600, 720),
                 'pts': [(700, 600), (1500, 1000), (2400, 700)],
                 'build': [(420, 760, 220, 150, _e[18]), (1120, 800, 240, 160, "\u6302\u673a\u6c60"),
                           (2280, 1520, 200, 140, "\u4f20\u9001\u9635"), (2000, 420, 180, 120, "\u836f\u5703")]})
SLOTN = ["\u6b66\u5668", "\u8863\u670d", "\u5934\u76d4", "\u9879\u94fe", "\u624b\u956f", "\u6212\u6307"]
EQUIP_N = ["\u5251", "\u7532", "\u76d4", "\u94fe", "\u956f", "\u6212"]
YUAN = {"\u5f15\u6c14\u4e39": 2, "\u805a\u6c14\u4e39": 5, "\u51dd\u5143\u4e39": 12, "\u6d17\u9ad3\u4e39": 3, "\u7834\u5883\u4e39": 6,
        "\u6dec\u4f53\u4e39": 18, WUJI: 30, SHEN_PILL: 40}

POOL_XY = (700, 1900)
PAL = [('#1b2430', '#161e27', '#232f3c', '#2a3946', '#3c5262', '#7aa8c0', '#0f161c', '#d0e4f0'),
       ('#241a24', '#1e151f', '#31232f', '#3a2a38', '#4e3a4a', '#b07aa8', '#140d14', '#e8c8e0'),
       ('#1a2418', '#151f14', '#243020', '#2c3a28', '#3e5234', '#7fae70', '#0f170e', '#d6ecc0'),
       ('#241f14', '#1e1a10', '#2e2818', '#3a3220', '#4c4028', '#c8b04a', '#15120a', '#f8e8b0'),
       ('#1a1f24', '#151a1f', '#222a30', '#2a343c', '#3a4a54', '#8aa8bc', '#0e1216', '#dce8f0'),
       ('#241618', '#1e1214', '#342024', '#3e262a', '#54343a', '#d07a7a', '#140c0e', '#f8d0d0'),
       ('#141c22', '#101820', '#1c2830', '#243440', '#2e4550', '#5e94a8', '#0b1216', '#a8dce8'),
       ('#221e18', '#1c1914', '#2c2820', '#363028', '#464036', '#b0a080', '#120f0b', '#eee4cc')]
NEW_M = [
    ("\u7384\u51b0\u8c37", "\u96ea\u9b45", '#8ec8e0', "\u8c37\u4e3b", '#d8f0ff', "\u7384\u51b0\u4e39", "\u51b0\u5fc3\u6bbf"),
    ("\u5e7d\u7bc1\u6797", "\u7bc1\u7075", '#6ea86e', "\u6797\u738b", '#a8e0a0', "\u5e7d\u7bc1\u4e39", "\u7bc1\u6728\u7960"),
    ("\u8d64\u9704\u5cad", "\u8d64\u7fbd", '#e0603a', "\u5cad\u541b", '#ffb070', "\u8d64\u9704\u4e39", "\u8d64\u9704\u6bbf"),
    ("\u82cd\u5ca9\u5ce1", "\u5ca9\u5080", '#9a9a92', "\u5ce1\u4e3b", '#d8d8d0', "\u82cd\u5ca9\u4e39", "\u82cd\u5ca9\u6bbf"),
    ("\u78a7\u6ce2\u6f6d", "\u6c34\u9b3c", '#5a9ec8', "\u6f6d\u541b", '#a8dcf8', "\u78a7\u6ce2\u4e39", "\u6c34\u6708\u5bab"),
    ("\u7d2b\u4e91\u5761", "\u4e91\u9b45", '#a88ad0', "\u5761\u4e3b", '#d8c0f0', "\u7d2b\u4e91\u4e39", "\u7d2b\u4e91\u7960"),
    ("\u94c1\u58c1\u5d16", "\u94c1\u80cc", '#8e8e96', "\u5d16\u4e3b", '#d0d0d8', "\u94c1\u58c1\u4e39", "\u94c1\u58c1\u5821"),
    ("\u98ce\u54ed\u5c97", "\u98ce\u5996", '#8ab0c0', "\u5c97\u738b", '#c8e8f8', "\u98ce\u54ed\u4e39", "\u98ce\u54ed\u53f0"),
    ("\u6708\u7259\u6cc9", "\u6708\u9b44", '#e8e0b0', "\u6cc9\u7075", '#fff8d0', "\u6708\u7259\u4e39", "\u6708\u6cc9\u9601"),
    ("\u65ad\u9b42\u5761", "\u9b42\u5352", '#8a7fbb', "\u5761\u738b", '#c0a8f0', "\u65ad\u9b42\u4e39", "\u65ad\u9b42\u6bbf"),
    ("\u67af\u9aa8\u539f", "\u9aa8\u5352", '#c8c2b0', "\u539f\u4e3b", '#f0ead0', "\u67af\u9aa8\u4e39", "\u67af\u9aa8\u6bbf"),
    ("\u96f7\u9706\u53f0", "\u96f7\u5352", '#c8b04a', "\u96f7\u5c0a", '#ffe28a', "\u96f7\u9706\u4e39", "\u96f7\u53f0"),
    ("\u7384\u9f9f\u5c9b", "\u9f9f\u5c06", '#4e8a6a', "\u9f9f\u738b", '#8ed0a0', "\u7384\u9f9f\u4e39", "\u9f9f\u7532\u5bab"),
    ("\u706b\u4e91\u6d1e", "\u706b\u7075", '#e0603a', "\u6d1e\u4e3b", '#ffb070', "\u706b\u4e91\u4e39", "\u706b\u4e91\u6bbf"),
    ("\u9752\u7af9\u575e", "\u7af9\u5996", '#5f9e63', "\u575e\u4e3b", '#a8e08a', "\u9752\u7af9\u4e39", "\u7af9\u575e"),
    ("\u5bd2\u971c\u5173", "\u971c\u5996", '#9ec8e0', "\u5173\u4e3b", '#e0f4ff', "\u5bd2\u971c\u4e39", "\u5bd2\u971c\u9601"),
    ("\u5e7d\u5170\u8c37", "\u5170\u9b45", '#a07ab0', "\u8c37\u4e3b", '#d0a8e0', "\u5e7d\u5170\u4e39", "\u5e7d\u5170\u7960"),
    ("\u8d64\u971e\u5c71", "\u971e\u7075", '#d07a4a', "\u5c71\u541b", '#f0b070', "\u8d64\u971e\u4e39", "\u8d64\u971e\u6bbf"),
    ("\u767d\u77f3\u6ee9", "\u77f3\u7075", '#b0b0a8', "\u6ee9\u4e3b", '#e8e8e0', "\u767d\u77f3\u4e39", "\u767d\u77f3\u6ee9"),
    ("\u78a7\u9704\u5cf0", "\u9704\u7075", '#6ec8d0', "\u5cf0\u4e3b", '#b0f0f8', "\u78a7\u9704\u4e39", "\u78a7\u9704\u6bbf"),
    ("\u58a8\u5ca9\u8c37", "\u58a8\u5996", '#7a7a92', "\u8c37\u738b", '#b0b0d0', "\u58a8\u5ca9\u4e39", "\u58a8\u5ca9\u6bbf"),
    ("\u91d1\u4e4c\u5cad", "\u91d1\u4e4c", '#e8c060', "\u5cad\u5c0a", '#fff0b0', "\u91d1\u4e4c\u4e39", "\u91d1\u4e4c\u53f0"),
    ("\u51b0\u5fc3\u6e56", "\u51b0\u9b44", '#8ec8e0', "\u6e56\u4e3b", '#d8f0ff', "\u51b0\u5fc3\u4e39", "\u51b0\u5fc3\u6e56"),
    ("\u7d2b\u7535\u6e0a", "\u7535\u7075", '#b09cf0', "\u6e0a\u4e3b", '#e0d0ff', "\u7d2b\u7535\u4e39", "\u7d2b\u7535\u6e0a"),
    ("\u957f\u98ce\u5ce1", "\u98ce\u7075", '#8ab0c0', "\u5ce1\u738b", '#c8e8f8', "\u957f\u98ce\u4e39", "\u957f\u98ce\u4ead"),
    ("\u843d\u661f\u539f", "\u661f\u7075", '#c8b8f0', "\u539f\u4e3b", '#f0e8ff', "\u843d\u661f\u4e39", "\u843d\u661f\u53f0"),
    ("\u7384\u94c1\u77ff", "\u77ff\u5996", '#8e8e96', "\u77ff\u4e3b", '#d0d0d8', "\u7384\u94c1\u4e39", "\u7384\u94c1\u7089"),
    ("\u5bd2\u5c71\u6e21", "\u6e21\u7075", '#7aa8c0', "\u6e21\u4e3b", '#b8e0f0', "\u5bd2\u5c71\u4e39", "\u5bd2\u5c71\u6e21"),
    ("\u9752\u9cde\u6f6d", "\u9cde\u5996", '#5a9e8a', "\u6f6d\u4e3b", '#9ed0c0', "\u9752\u9cde\u4e39", "\u9752\u9cde\u6bbf"),
    ("\u8d64\u58c1\u5d16", "\u58c1\u7075", '#d07a5a', "\u5d16\u541b", '#f8b090', "\u8d64\u58c1\u4e39", "\u8d64\u58c1\u5d16"),
    ("\u7d2b\u7af9\u575e", "\u7af9\u7075", '#9a7ab0', "\u575e\u4e3b", '#d0b0e8', "\u7d2b\u7af9\u4e39", "\u7d2b\u7af9\u575e"),
    ("\u94f6\u6c99\u6d32", "\u6c99\u7075", '#c8c0a0', "\u6d32\u4e3b", '#f0e8c8', "\u94f6\u6c99\u4e39", "\u94f6\u6c99\u6d32"),
    ("\u9b54\u6e0a\u53e3", "\u6e0a\u9b54", '#7a5a9e', "\u6e0a\u738b", '#b08ad8', "\u9b54\u6e0a\u4e39", "\u9b54\u6e0a\u53e3"),
    ("\u5929\u98ce\u53f0", "\u98ce\u9b54", '#8ab0c0', "\u53f0\u4e3b", '#c8e8f8', "\u5929\u98ce\u4e39", "\u5929\u98ce\u53f0"),
    ("\u78a7\u8840\u539f", "\u8840\u7075", '#c05a5a', "\u539f\u541b", '#f09090', "\u78a7\u8840\u4e39", "\u78a7\u8840\u6bbf"),
    ("\u7384\u51a5\u6d77", "\u51a5\u7075", '#4e7a8a', "\u6d77\u4e3b", '#8ac0d0', "\u7384\u51a5\u4e39", "\u7384\u51a5\u5bab"),
    ("\u8d64\u708e\u5cf0", "\u708e\u7075", '#e0603a', "\u5cf0\u4e3b", '#ffb070', "\u8d64\u708e\u4e39", "\u8d64\u708e\u6bbf"),
    ("\u4e5d\u5e7d\u6bbf", "\u5e7d\u7075", '#6a5a8a', "\u6bbf\u4e3b", '#a890c8', "\u4e5d\u5e7d\u4e39", "\u4e5d\u5e7d\u6bbf"),
]
_prev = 205000
for _k, _t in enumerate(NEW_M):
    _pal = PAL[_k % len(PAL)]
    _req = int(_prev * 1.28)
    MAPS.append({'name': _t[0], 'req': _req, 'hp': int(320000 * (1.26 ** (_k + 1))),
                 'atk': int(170 * (1.24 ** (_k + 1))), 'spd': 170 + _k,
                 'mob': (_t[1], _t[2]), 'boss': (_t[3], _t[4]),
                 'scene': ('tree', 'rock', 'lava', 'water')[_k % 4],
                 'bg': _pal[0], 'grid': _pal[1], 'dec': _pal[2], 'bld': _pal[3],
                 'roof': _pal[4], 'edge': _pal[5], 'door': _pal[6], 'ink': _pal[7],
                 'pill': _t[5], 'pool': (1600, 1200), 'spawn_pt': (1900, 1200),
                 'boss_pt': (2600, 720),
                 'pts': [(700, 600), (1500, 1000), (2400, 700)],
                 'build': [(420, 760, 220, 150, _t[6]), (1120, 800, 240, 160, "\u6302\u673a\u6c60"),
                           (2280, 1520, 200, 140, "\u4f20\u9001\u9635"), (2000, 420, 180, 120, "\u836f\u5703")]})
    PILLS[_t[5]] = (int(260 * (1.32 ** _k)), 18 + _k * 2, _pal[5])
    YUAN[_t[5]] = 20 + _k * 5
    _prev = _req
SEAMAPS = [
    ("\u9752\u6728\u7075\u589f", "\u9752\u6728", 230000, 320000, 1250, 168, "\u85e4\u5996", '#4e9e63', "\u85e4\u738b", '#a8e8a0',
     'tree', '#18231a', '#141d16', '#202c22', '#283a2c', '#344a36', '#5e8a62', '#0e150f',
     '#d0ecc0', "\u9752\u6728\u6bbf"),
    ("\u8d64\u708e\u7194\u7a9f", "\u8d64\u708e", 280000, 400000, 1500, 172, "\u708e\u9b54", '#e0603a', "\u7194\u4e3b", '#ffb070',
     'lava', '#2a1a14', '#241410', '#34201a', '#402620', '#523026', '#e0603a', '#180c08',
     '#ffd0a0', "\u7194\u7a9f"),
    ("\u91d1\u6208\u53e4\u6218\u573a", "\u91d1\u6208", 340000, 480000, 1750, 176, "\u6208\u9b42", '#c8b04a', "\u6208\u795e", '#ffe28a',
     'rock', '#24211a', '#1e1c16', '#2e2a20', '#3a3528', '#4c4434', '#c8b04a', '#141209',
     '#f8ecc0', "\u53e4\u6218\u53f0"),
    ("\u7384\u6c34\u5bd2\u6e0a", "\u7384\u6c34", 420000, 580000, 2050, 180, "\u5bd2\u9b44", '#5a9ec8', "\u6e0a\u541b", '#a8dcf8',
     'water', '#141c24', '#101820', '#1c2834', '#243444', '#2e4452', '#5a9ec8', '#0a1014',
     '#c8e8f8', "\u5bd2\u6e0a\u5bab"),
    ("\u9ec4\u571f\u9675", "\u9ec4\u571f", 520000, 700000, 2400, 184, "\u571f\u7075", '#b08a4a', "\u9675\u4e3b", '#e8c890',
     'lava', '#221d14', '#1c1810', '#2c2618', '#383020', '#4a4028', '#b08a4a', '#151008',
     '#f0d8b0', "\u9675\u5bab"),
]
for _sm in SEAMAPS:
    MAPS.append({'name': _sm[0], 'req': _sm[2], 'hp': _sm[3], 'atk': _sm[4], 'spd': _sm[5],
                 'mob': (_sm[6], _sm[7]), 'boss': (_sm[8], _sm[9]), 'scene': _sm[10],
                 'bg': _sm[11], 'grid': _sm[12], 'dec': _sm[13], 'bld': _sm[14],
                 'roof': _sm[15], 'edge': _sm[16], 'door': _sm[17], 'ink': _sm[18],
                 'season': _sm[1], 'pool': (1600, 1200), 'spawn_pt': (1900, 1200),
                 'boss_pt': (2600, 720),
                 'pts': [(700, 600), (1500, 1000), (2400, 700)],
                 'build': [(420, 760, 220, 150, _sm[19]),
                           (2280, 1520, 200, 140, "\u8d5b\u5b63\u796d\u575b"),
                           (2000, 420, 180, 120, "\u8d5b\u5b63\u5b9d\u9601")]})
MAPS.append({'name': "\u901a\u5929\u5854", 'req': 8000, 'hp': 2600, 'atk': 42, 'spd': 150,
             'mob': ("\u5854\u536b", '#c8b04a'), 'boss': ("\u5854\u4e3b", '#ffe28a'), 'scene': 'rock',
             'bg': '#201d16', 'grid': '#1a1811', 'dec': '#2a2620', 'bld': '#332e22',
             'edge': '#8a7a3a', 'roof': '#4a4228', 'door': '#141109', 'ink': '#f0e0a8',
             'tower': True, 'pool': (1600, 1200), 'spawn_pt': (1900, 1200),
             'boss_pt': (1600, 600),
             'pts': [(700, 600), (1500, 1000), (2400, 700)],
             'build': [(1300, 1020, 300, 180, "\u901a\u5929\u5854"), (2000, 560, 200, 140, "\u767b\u5854\u53f0")]})
MAPS.append({'name': "\u767e\u5de5\u574a", 'req': 0, 'func': True, 'ti': 0, 'hp': 140, 'atk': 4, 'spd': 90,
             'mob': ("\u574a\u5080", '#b0a080'), 'boss': ("\u574a\u4e3b", '#e8c060'), 'scene': 'rock',
             'bg': '#1e1b14', 'grid': '#1a1711', 'dec': '#2b2619', 'bld': '#302a1c',
             'edge': '#8a7440', 'roof': '#40361f', 'door': '#120f08', 'ink': '#f0e0b0',
             'pool': (1600, 1200), 'spawn_pt': (1900, 1200), 'boss_pt': (2700, 380),
             'pts': [(700, 600), (1500, 1000), (2400, 700), (600, 1400), (1700, 1500),
                     (2600, 1500), (700, 2050), (1500, 2100), (2600, 2050), (1150, 750),
                     (2250, 1000), (390, 1750)],
             'build': [(260, 300, 240, 160, "\u767e\u5de5\u574a"), (960, 260, 200, 140, "\u4e39\u623f"),
                       (1560, 300, 200, 140, "\u836f\u5703"), (2180, 260, 200, 140, "\u70bc\u5668\u574a"),
                       (2740, 460, 200, 140, "\u9274\u5b9a\u53f0"), (300, 900, 220, 150, "\u4f20\u9001\u9635"),
                       (980, 880, 200, 140, "\u60ac\u8d4f\u680f"), (1660, 880, 200, 140, "\u4ed3\u5e93"),
                       (2320, 900, 200, 140, "\u7075\u5ba0\u680f"), (400, 1560, 220, 150, "\u529f\u6cd5\u7891"),
                       (1120, 1540, 200, 140, "\u5ba2\u6808"), (1820, 1560, 200, 140, "\u5546\u4f1a"),
                       (2480, 1560, 200, 140, "\u5360\u661f\u53f0"), (2760, 1200, 200, 140, "\u500d\u7387\u9f9b"), (700, 2080, 200, 140, "\u796d\u575b"),
                       (1500, 2080, 200, 140, "\u5b9d\u9601"), (2200, 2080, 200, 140, "\u64c2\u53f0"),
                       (2700, 2080, 200, 140, "\u8f6e\u56de\u53f0")]})
DGM = [
    {'name': "\u6d1e\u5929\u4e00\u5c42", 'req': 0, 'hp': 900, 'atk': 22, 'spd': 140,
     'mob': ("\u6d1e\u5b88", '#a8b0c0'), 'boss': ("\u6d1e\u4e3b", '#e8d8a0'), 'scene': 'rock',
     'bg': '#161a20', 'grid': '#12161c', 'dec': '#1e242e', 'bld': '#262c36',
     'edge': '#55637a', 'roof': '#2e3642', 'door': '#0e1116', 'ink': '#dfe6f0',
     'dg': True, 'lun_req': 0, 'pill': "\u9020\u5316\u4e39", 'ti': 12, 'pool': POOL_XY,
     'spawn_pt': (1900, 1200), 'boss_pt': (2600, 720),
     'pts': [(700, 600), (1500, 1000), (2400, 700)],
     'build': [(420, 760, 220, 150, "\u6302\u673a\u6c60"), (2280, 1520, 200, 140, "\u5c42\u95e8")]},
    {'name': "\u6d1e\u5929\u4e8c\u5c42", 'req': 0, 'hp': 4200, 'atk': 60, 'spd': 150,
     'mob': ("\u5c42\u5996", '#b08ac0'), 'boss': ("\u5c42\u4e3b", '#e0b0ff'), 'scene': 'rock',
     'bg': '#191426', 'grid': '#151020', 'dec': '#221a30', 'bld': '#2a2038',
     'edge': '#6a4f86', 'roof': '#352745', 'door': '#0f0a17', 'ink': '#e8dcf5',
     'dg': True, 'lun_req': 1, 'pill': "\u500d\u7387\u4e39", 'pills': ["\u9020\u5316\u4e39", "\u500d\u7387\u4e39"], 'ti': 24,
     'pool': POOL_XY,
     'spawn_pt': (1900, 1200), 'boss_pt': (2600, 720),
     'pts': [(700, 600), (1500, 1000), (2400, 700)],
     'build': [(420, 760, 220, 150, "\u6302\u673a\u6c60"), (2280, 1520, 200, 140, "\u5c42\u95e8")]},
    {'name': "\u6d1e\u5929\u4e09\u5c42", 'req': 0, 'hp': 18000, 'atk': 160, 'spd': 160,
     'mob': ("\u6d1e\u5929\u517d", '#c07a5a'), 'boss': ("\u6d1e\u5929\u4e3b\u5bb0", '#ffb070'), 'scene': 'lava',
     'bg': '#201410', 'grid': '#1a100c', 'dec': '#2c1a14', 'bld': '#362018',
     'edge': '#8a5232', 'roof': '#3e2418', 'door': '#120b08', 'ink': '#f5e0c8',
     'dg': True, 'lun_req': 3, 'tier_need': 30, 'pill': "\u500d\u7387\u4e39",
     'pills': ["\u500d\u7387\u4e39", "\u6df7\u5143\u4e39", "\u9020\u5316\u4e39"], 'ti': 36,
     'pool': POOL_XY, 'spawn_pt': (1900, 1200), 'boss_pt': (2600, 720),
     'pts': [(700, 600), (1500, 1000), (2400, 700)],
     'build': [(420, 760, 220, 150, "\u6302\u673a\u6c60"), (2280, 1520, 200, 140, "\u8f6e\u53f0"),
               (2000, 420, 180, 120, "\u5c42\u95e8")]},
    {'name': "\u6d1e\u5929\u56db\u5c42", 'req': 0, 'hp': 90000, 'atk': 380, 'spd': 170,
     'mob': ("\u6d1e\u5929\u9b54", '#d07a8a'), 'boss': ("\u6d1e\u5929\u4e3b\u5bb0", '#ff8ad0'), 'scene': 'lava',
     'bg': '#1d1218', 'grid': '#180e14', 'dec': '#2a1822', 'bld': '#341e28',
     'edge': '#8a526a', 'roof': '#3e2430', 'door': '#120b0f', 'ink': '#f5d8e8',
     'dg': True, 'lun_req': 5, 'tier_need': 50, 'pill': WUJI,
     'pills': [WUJI, "\u6df7\u5143\u795e\u4e39", "\u9020\u5316\u4e39"], 'ti': 48,
     'pool': POOL_XY, 'spawn_pt': (1900, 1200), 'boss_pt': (2600, 720),
     'pts': [(700, 600), (1500, 1000), (2400, 700)],
     'build': [(420, 760, 220, 150, "\u6302\u673a\u6c60"), (2280, 1520, 200, 140, "\u8f6e\u56de\u53f0")]}]
for _d in DGM:
    MAPS.append(_d)

_lad = [i for i, m in enumerate(MAPS)
        if not (m.get('func') or m.get('tower') or m.get('dg'))]
for _k, _i in enumerate(_lad):
    if _k == 0:
        MAPS[_i]['req'] = 0
        continue
    MAPS[_i]['req'] = int(60 * (10000 ** (_k - 1)))
    MAPS[_i]['hp'] = max(MAPS[_i]['hp'], int(MAPS[_i]['req'] * 0.25), 40 + 40 * _k)
    MAPS[_i]['atk'] = max(MAPS[_i]['atk'], int(MAPS[_i]['req'] * 0.04), 5 + 3 * _k)
_dgn = [i for i, m in enumerate(MAPS) if m.get('dg')]
for _k, _i in enumerate(_dgn):
    _lm = 100 ** int(MAPS[_i].get('lun_req', 0) or 0)
    MAPS[_i]['req'] = 0
    MAPS[_i]['hp'] = int(MAPS[_i]['hp'] * _lm)
    MAPS[_i]['atk'] = int(MAPS[_i]['atk'] * _lm)

TOWER_I = [i for i, m in enumerate(MAPS) if m.get('tower')][0]
BASE_MAP = [(m['req'], m['hp'], m['atk']) for m in MAPS]
LAD_K = {}
for _k2, _i2 in enumerate([i for i, m in enumerate(MAPS)
                           if not (m.get('func') or m.get('tower') or m.get('dg'))]):
    LAD_K[_i2] = _k2


def apply_lun_scale(lun_n):
    d = 10000 ** int(lun_n)
    for _i, _m in enumerate(MAPS):
        if _m.get('func') or _m.get('tower') or _m.get('dg'):
            continue
        r0, hp0, atk0 = BASE_MAP[_i]
        if not r0:
            _m['req'] = 0
            continue
        _k = LAD_K.get(_i, 0)
        r = max(int(r0 // d), 60 * _k)
        _m['early'] = bool(_k and int(r0 // d) < 60 * _k)
        _m['req'] = r
        _m['hp'] = max(1, int(r * 0.25), 40 + 40 * _k)
        _m['atk'] = max(1, int(r * 0.04), 5 + 3 * _k)
for _m in MAPS:
    _m['pool'] = POOL_XY
    _m['build'] = [((POOL_XY[0] - 120, POOL_XY[1] - 84, 240, 168, "\u6302\u673a\u6c60") if nm == "\u6302\u673a\u6c60"
                    else (x, y, bw, bh, nm)) for (x, y, bw, bh, nm) in _m['build']]

SIG = [("\u5c71\u95e8\u7891", 'stat'), ("\u8bb8\u613f\u4e95", 'heal'), ("\u7075\u7530", 'pill'), ("\u85cf\u5b9d\u6d1e", 'loot'),
       ("\u8bd5\u5251\u77f3", 'trial'), ("\u7948\u661f\u53f0", 'sea'), ("\u8001\u6811\u836b", 'heal'), ("\u4e39\u971e\u7089", 'melt'),
       ("\u5996\u9aa8\u5806", 'loot'), ("\u9759\u5fc3\u6d1e", 'stat')]
SIG_POS = [(180, 330), (280, 2120), (520, 1160), (1480, 300), (2380, 300),
           (2830, 1130), (2690, 1770), (1800, 2180), (900, 2110), (640, 690)]
SIG_KIND = {nm: kd for nm, kd in SIG}
for _i, _m in enumerate(MAPS):
    if _m.get('func'):
        continue
    _nm, _kd = SIG[_i % len(SIG)]
    _px, _py = SIG_POS[_i % len(SIG_POS)]
    _m['build'].append((_px, _py, 190, 130, _nm))

PILLS["\u9020\u5316\u4e39"] = (0, 0, '#ffe28a')
PILLS["\u500d\u7387\u4e39"] = (0, 0, '#7be0d8')
PILLS["\u6df7\u5143\u4e39"] = (0, 0, '#d8a0ff')
for _i, _mm in enumerate(MAPS):
    _pn = _mm.get('pill')
    if _pn and _pn not in PILLS:
        _ti = int(_mm.get('ti', _i))
        PILLS[_pn] = (int(240 * (1.9 ** _ti)), int(20 * (1.4 ** _ti)), '#9ad8ff')
        YUAN.setdefault(_pn, max(1, int(2 * (1.3 ** _ti))))

PILL_T = {}
for _i, _mm in enumerate(MAPS):
    if _mm.get('pill'):
        PILL_T[_mm['pill']] = _i


def roll_pill(tier):
    tier = max(0, min(len(MAPS) - 1, int(tier)))
    pool = [("\u5f15\u6c14\u4e39", 64), ("\u805a\u6c14\u4e39", 26), ("\u51dd\u5143\u4e39", 6), ("\u6d17\u9ad3\u4e39", 12), ("\u7834\u5883\u4e39", 9)]
    for _nm, _ti in PILL_T.items():
        if _ti <= tier + 1:
            pool.append((_nm, max(2, 14 - (tier - _ti) * 2)))
    return random.choices([x[0] for x in pool], weights=[x[1] for x in pool])[0]


BLD_ACT = [("\u6302\u673a\u6c60", "\u5f00\u5173\u6302\u673a"), ("\u4e39\u623f", "\u7194\u4e39\u70bc\u4e39"), ("\u836f\u5703", "\u91c7\u6458\u4e39\u836f"),
           ("\u70bc\u5668\u574a", "\u6253\u5f00\u88c5\u5907"), ("\u7089", "\u6253\u5f00\u88c5\u5907"), ("\u796d\u575b", "\u6253\u5f00\u8d5b\u5b63"),
           ("\u5b9d\u9601", "\u8d5b\u5b63\u70b9\u6362\u4e39"),
           ("\u4f20\u9001\u9635", "\u6253\u5f00\u5730\u56fe"), ("\u901a\u5929\u5854", "\u767b\u5854"), ("\u767b\u5854\u53f0", "\u767b\u5854"),
           ("\u708e\u6c60", "\u708e\u6c60\u6dec\u4f53"), ("\u8bd5\u70bc\u53f0", "\u53ec\u602a\u8bd5\u70bc"),
           ("\u9274\u5b9a\u53f0", "\u88c5\u5907\u9274\u5b9a"), ("\u60ac\u8d4f\u680f", "\u67e5\u770b\u4efb\u52a1"), ("\u4ed3\u5e93", "\u6253\u5f00\u80cc\u5305"),
           ("\u7075\u5ba0\u680f", "\u67e5\u770b\u7075\u5ba0"), ("\u529f\u6cd5\u7891", "\u53c2\u609f\u529f\u6cd5"), ("\u5ba2\u6808", "\u6b47\u811a\u56de\u8840"),
           ("\u5546\u4f1a", "\u4e39\u5143\u6362\u4e39"), ("\u5360\u661f\u53f0", "\u5360\u535c\u6c14\u8fd0"), ("\u64c2\u53f0", "\u6311\u6218\u64c2\u53f0"), ("\u8f6e\u56de\u53f0", "\u8f6e\u56de\u8f6c\u751f"),
           ("\u5c71\u95e8\u7891", "\u53c2\u609f\u4fee\u4e3a"), ("\u8bb8\u613f\u4e95", "\u7597\u4f24"), ("\u7075\u7530", "\u91c7\u4e39"),
           ("\u85cf\u5b9d\u6d1e", "\u638f\u4e39\u5143"), ("\u8bd5\u5251\u77f3", "\u53ec\u8bd5\u70bc"), ("\u7948\u661f\u53f0", "\u6362\u8d5b\u5b63\u70b9"),
           ("\u8001\u6811\u836b", "\u7597\u4f24"), ("\u4e39\u971e\u7089", "\u7194\u4e39"), ("\u5996\u9aa8\u5806", "\u7206\u4e39"),
           ("\u9759\u5fc3\u6d1e", "\u6dec\u4f53"), ("\u5c42\u95e8", "\u8fdb\u4e0b\u4e00\u5c42"), ("\u500d\u7387\u9f9b", "\u53d6\u500d\u7387\u4e39")]
PETS = [("\u7075\u72d0", '#e8a0c0', 'crit', 0.02), ("\u7384\u9f9f", '#6ec878', 'hp', 0.03),
        ("\u8d64\u96c0", '#f0825a', 'atk', 0.03), ("\u767d\u6cfd", '#d8f0f8', 'df', 0.035),
        ("\u9752\u9e3e", '#7ad0e8', 'drain', 0.02), ("\u706b\u51e4", '#f05a3a', 'dmg', 0.02),
        ("\u96f7\u9e70", '#c8b04a', 'atk', 0.04), ("\u51b0\u87fe", '#8ec8e0', 'hp', 0.045),
        ("\u9e92\u9e9f", '#e8c060', 'crit', 0.035), ("\u9955\u992e", '#b07aa8', 'dmg', 0.03),
        ("\u91d1\u87fe", '#f0d060', 'drain', 0.03), ("\u7384\u72d0", '#8a7ad0', 'df', 0.045),
        ("\u8d64\u9f99", '#e05a4a', 'atk', 0.05), ("\u767d\u9e64", '#e8e8e0', 'crit', 0.024)]
PET_MAP = {x[0]: x for x in PETS}
PET_SKILL = {
    "\u7075\u72d0": ("\u9b45\u5f71\u88ad", 'nuke', 3.0, 8.0, "\u6251\u5411\u6700\u8fd1\u5996\u7269\u9020\u6210\u4e09\u500d\u653b\u51fb\u4f24\u5bb3"),
    "\u7384\u9f9f": ("\u9f9f\u606f", 'heal', 0.12, 10.0, "\u56de\u590d\u4e00\u6210\u4e8c\u6c14\u8840"),
    "\u8d64\u96c0": ("\u96c0\u708e", 'aoe', 1.2, 9.0, "\u5468\u8eab\u71c3\u706b\uff0c\u707c\u4f24\u5468\u56f4\u5996\u7269"),
    "\u767d\u6cfd": ("\u767d\u6cfd\u5e87\u4f51", 'guard', 0.10, 12.0, "\u516b\u79d2\u5185\u51cf\u4f24\u4e00\u6210"),
    "\u9752\u9e3e": ("\u9752\u9e3e\u56de\u6625", 'heal', 0.08, 9.0, "\u56de\u590d\u6c14\u8840\u5e76\u6e05\u53bb\u5c11\u91cf\u4e39\u6bd2"),
    "\u706b\u51e4": ("\u51e4\u706b\u71ce\u539f", 'aoe', 1.8, 10.0, "\u70c8\u706b\u56db\u6563\uff0c\u8303\u56f4\u4f24\u5bb3\u66f4\u9ad8"),
    "\u96f7\u9e70": ("\u96f7\u6b9b", 'nuke', 4.0, 9.0, "\u96f7\u51fb\u6700\u8fd1\u5996\u7269\uff0c\u56db\u500d\u653b\u51fb\u4f24\u5bb3"),
    "\u51b0\u87fe": ("\u5bd2\u87fe\u5410\u606f", 'aoe', 1.0, 8.0, "\u5bd2\u6c14\u5916\u653e\uff0c\u51bb\u4f24\u5468\u56f4\u5996\u7269"),
    "\u9e92\u9e9f": ("\u9e92\u9e9f\u7965\u745e", 'crit', 0.15, 12.0, "\u516b\u79d2\u5185\u66b4\u51fb\u63d0\u9ad8\u4e00\u6210\u4e94"),
    "\u9955\u992e": ("\u541e\u5929", 'yuan', 40.0, 10.0, "\u541e\u4e0b\u4e00\u53e3\u7075\u6c14\uff0c\u5f97\u4e39\u5143"),
    "\u91d1\u87fe": ("\u91d1\u87fe\u732e\u5b9d", 'yuan', 30.0, 8.0, "\u5410\u51fa\u8d22\u6c14\uff0c\u5f97\u4e39\u5143"),
    "\u7384\u72d0": ("\u5e7b\u72d0", 'guard', 0.08, 10.0, "\u516b\u79d2\u5185\u53d7\u5230\u7684\u4f24\u5bb3\u51cf\u5c11\u767e\u5206\u4e4b\u516b"),
    "\u8d64\u9f99": ("\u9f99\u606f", 'aoe', 2.4, 12.0, "\u55b7\u5410\u9f99\u606f\uff0c\u5927\u8303\u56f4\u91cd\u521b"),
    "\u767d\u9e64": ("\u9e64\u821e\u6e05\u5fc3", 'cleanse', 0.35, 12.0, "\u6e05\u53bb\u4e09\u6210\u4e94\u4e39\u6bd2"),
}
LOTTERY = [("\u5f15\u6c14\u4e39", 3, 26), ("\u805a\u6c14\u4e39", 3, 20), ("\u51dd\u5143\u4e39", 2, 15),
           ("\u6d17\u9ad3\u4e39", 2, 10), ("\u7834\u5883\u4e39", 2, 10), ("\u6dec\u4f53\u4e39", 3, 9),
           ("\u500d\u7387\u4e39", 1, 6), ("\u9020\u5316\u4e39", 1, 3), ("\u6df7\u5143\u4e39", 1, 2)]
LOT_N = sum(v for _, _, v in LOTTERY)
SEA_ACH = [("\u65a9\u5996\u4e09\u5341", 30, 'sea_kill', ('yuan', 40)),
           ("\u540c\u4fee\u6597\u6cd5 3 \u6b21", 3, 'sea_pvp', ('yuan', 300)),
           ("\u51fb\u6740\u540c\u4fee 1 \u6b21", 1, 'sea_pvp_kill', ('pill', "\u6df7\u5143\u4e39", 1)),
           ("\u4e16\u754c\u9891\u9053\u53d1\u8a00 5 \u6b21", 5, 'sea_chat', ('yuan', 120)),
           ("\u65a9\u5996\u4e00\u767e", 100, 'sea_kill', ('pill', "\u51dd\u5143\u4e39", 3)),
           ("\u9547\u6740\u4e09\u5c0a BOSS", 3, 'sea_boss', ('yuan', 60)),
           ("\u79d8\u5883\u901a\u5173\u4e00\u6b21", 1, 'sea_dg', ('pill', "\u805a\u6c14\u4e39", 5)),
           ("\u901a\u5929\u5854\u5341\u5c42", 10, 'sea_tw', ('yuan', 120)),
           ("\u9650\u5b9a\u56fe\u65a9\u5996 40", 40, 'sea_lim', ('yuan', 150)),
           ("\u9650\u5b9a\u56fe\u9547 BOSS", 1, 'sea_lb', ('pill', "\u7834\u5883\u4e39", 3)),
           ("\u500d\u7387\u4e39\u5341\u9897", 10, 'sea_mn', ('pill', "\u500d\u7387\u4e39", 3)),
           ("\u500d\u7387\u5230\u4e09\u500d", 30, 'sea_rate', ('yuan', 300)),
           ("\u6d1e\u5929\u4e09\u5c42\u901a\u5173", 3, 'sea_dg3', ('pill', "\u7834\u5883\u4e39", 3)),
           ("\u5f00\u5b63\u8fdb\u9650\u5b9a\u56fe", 1, 'sea_op', ('yuan', 200)),
           ("\u699c\u4e0a\u6709\u540d", 1, 'sea_rk', ('pill', "\u51dd\u5143\u4e39", 5)),
           ("\u8d5b\u5b63\u65a9\u5996\u4e94\u767e", 500, 'sea_kill', ('yuan', 500)),
           ("\u8d5b\u5b63\u5854\u5c42\u4e09\u5341", 30, 'sea_tw', ('pill', "\u7834\u5883\u4e39", 3)),
           ("\u8d5b\u5b63\u9547 BOSS \u4e8c\u5341", 20, 'sea_boss', ('yuan', 800)),
           ("\u574a\u5e02\u4e92\u52a8 30 \u6b21", 30, 'sea_bld', ('yuan', 90)),
           ("\u574a\u5e02\u4e92\u52a8 120 \u6b21", 120, 'sea_bld', ('pill', "\u51dd\u5143\u4e39", 5)),
           ("\u8f6e\u56de\u4e00\u6b21", 1, 'sea_lun', ('pill', "\u7834\u5883\u4e39", 2)),
           ("\u8f6e\u56de\u53f0\u53c2\u609f 5 \u6b21", 5, 'sea_lun_use', ('yuan', 150)),
           ("\u526f\u672c\u5f97\u9020\u5316\u4e39 3 \u9897", 3, 'sea_zao', ('yuan', 200)),
           ("\u526f\u672c\u901a\u5173 5 \u6b21", 5, 'sea_dg', ('pill', "\u7834\u5883\u4e39", 2)),
           ("\u8f6e\u56de\u5341\u6b21", 10, 'sea_lun', ('pill', "\u500d\u7387\u4e39", 3)),
           ("\u8f6e\u56de\u4e09\u5341\u6b21", 30, 'sea_lun', ('pill', "\u6df7\u5143\u4e39", 2)),
           ("\u7075\u5149\u521d\u542f", 1, 'sea_ling_use', ('yuan', 200)),
           ("\u7075\u5149\u8361\u5996\u4e8c\u767e", 200, 'sea_ling', ('pill', "\u51dd\u5143\u4e39", 3)),
           ("\u4e39\u5143\u62bd\u5956\u4e8c\u5341\u6b21", 20, 'sea_lot', ('pill', "\u500d\u7387\u4e39", 1)),
           ("\u672c\u5b63\u670d\u4e39\u4e94\u767e", 500, 'sea_eat', ('pill', "\u6df7\u5143\u4e39", 1))]
TASKS = [('k30', "\u521d\u5165\u4ed9\u9014 \u65a9\u5996\u4e09\u5341", 'kills', 30, ('yuan', 60)),
         ('k300', "\u9752\u4e91\u8840\u6218 \u65a9\u5996\u4e09\u767e", 'kills', 300, ('pill', "\u51dd\u5143\u4e39", 3)),
         ('k3000', "\u6a2a\u626b\u5343\u519b \u65a9\u5996\u4e09\u5343", 'kills', 3000, ('yuan', 600)),
         ('k2w', "\u5c38\u5c71\u8840\u6d77 \u65a9\u5996\u4e24\u4e07", 'kills', 20000, ('pill', "\u7834\u5883\u4e39", 2)),
         ('dr50', "\u7206\u4e39\u4e94\u5341", 'drops', 50, ('pill', "\u805a\u6c14\u4e39", 3)),
         ('eat50', "\u670d\u4e39\u4e94\u5341", 'eaten', 50, ('pill', "\u6dec\u4f53\u4e39", 2)),
         ('id10', "\u9274\u5b9d\u5341\u4ef6", 'ident', 10, ('yuan', 150)),
         ('tier3', "\u7b51\u57fa\u6709\u6210", 'tier', 3, ('yuan', 200)),
         ('tier6', "\u91d1\u4e39\u5927\u9053", 'tier', 6, ('pill', "\u7834\u5883\u4e39", 2)),
         ('tw20', "\u767b\u5854\u4e8c\u5341\u5c42", 'tw', 20, ('yuan', 400)),
         ('dg3', "\u79d8\u5883\u4e09\u901a", 'dg', 3, ('pill', "\u6d17\u9ad3\u4e39", 5)),
         ('boss6', "\u9547\u5b88\u516d\u56fe BOSS", 'boss', 6, ('yuan', 800))]

AFFIX = [("\u950b\u9510", 'atk', 2, 6), ("\u7834\u519b", 'atk', 3, 7), ("\u88c2\u7a7a", 'atk', 2, 5),
         ("\u65a9\u5cb3", 'atk', 4, 9), ("\u8d2a\u72fc", 'atk', 1, 4), ("\u8bdb\u90aa", 'atk', 3, 8),
         ("\u5929\u7f61", 'atk', 2, 6), ("\u788e\u661f", 'atk', 5, 10), ("\u711a\u5929", 'atk', 2, 7),
         ("\u91d1\u8eab", 'df', 1, 4), ("\u7384\u7532", 'df', 1, 3), ("\u9547\u5cb3", 'df', 2, 5),
         ("\u4e0d\u52a8", 'df', 1, 4), ("\u539a\u571f", 'df', 2, 6), ("\u94c1\u58c1", 'df', 1, 3),
         ("\u9f99\u9cde", 'df', 2, 5), ("\u5b88\u5fc3", 'df', 1, 4), ("\u62a4\u4f53", 'df', 2, 6),
         ("\u957f\u751f", 'hp', 8, 30), ("\u517b\u8840", 'hp', 10, 26), ("\u5f52\u5143", 'hp', 6, 22),
         ("\u7eed\u547d", 'hp', 12, 34), ("\u6df7\u5143", 'hp', 8, 28), ("\u751f\u7075", 'hp', 9, 24),
         ("\u56fa\u672c", 'hp', 7, 20), ("\u80ce\u606f", 'hp', 11, 32), ("\u5468\u5929", 'hp', 8, 26),
         ("\u6d1e\u7384", 'crit', 0.008, 0.02), ("\u660e\u5bdf", 'crit', 0.006, 0.016),
         ("\u9e70\u76ee", 'crit', 0.01, 0.022), ("\u5148\u673a", 'crit', 0.007, 0.018),
         ("\u7834\u7efd", 'crit', 0.009, 0.021), ("\u5fc3\u955c", 'crit', 0.006, 0.015),
         ("\u7075\u7280", 'crit', 0.011, 0.024), ("\u5929\u773c", 'crit', 0.008, 0.019),
         ("\u8840\u996e", 'drain', 0.006, 0.018), ("\u566c\u9b42", 'drain', 0.008, 0.02),
         ("\u593a\u9b44", 'drain', 0.005, 0.015), ("\u6c72\u5143", 'drain', 0.007, 0.019),
         ("\u541e\u7075", 'drain', 0.009, 0.022), ("\u996e\u8840", 'drain', 0.006, 0.016),
         ("\u5e7d\u54bd", 'drain', 0.007, 0.018), ("\u8680\u9aa8", 'drain', 0.01, 0.024),
         ("\u72c2\u66b4", 'dmg', 0.006, 0.018), ("\u706d\u5ea6", 'dmg', 0.008, 0.02),
         ("\u6740\u610f", 'dmg', 0.005, 0.016), ("\u52ab\u706b", 'dmg', 0.009, 0.022),
         ("\u7edd\u5c18", 'dmg', 0.007, 0.019), ("\u8840\u6012", 'dmg', 0.006, 0.017),
         ("\u9053\u4f24", 'dmg', 0.01, 0.024), ("\u65a9\u52ab", 'dmg', 0.008, 0.021),
         ("\u538b\u5236", 'dmg', 0.006, 0.015), ("\u5929\u7f5a", 'dmg', 0.009, 0.023),
         ("\u9634\u715e", 'atk', 3, 8), ("\u9633\u708e", 'hp', 9, 27), ("\u96f7\u7f5a", 'crit', 0.008, 0.02)]
ACH = [("\u65a9\u5996\u4e00\u4e07", 'kills', 10000, ('yuan', 3000)),
       ("\u65a9\u5996\u5341\u4e07", 'kills', 100000, ('yuan', 20000)),
       ("\u7206\u4e39\u4e00\u5343", 'drops', 1000, ('pill', "\u7834\u5883\u4e39", 5)),
       ("\u670d\u4e39\u4e94\u767e", 'eaten', 500, ('pill', "\u6dec\u4f53\u4e39", 5)),
       ("\u9274\u5b9d\u4e94\u5341\u4ef6", 'ident', 50, ('yuan', 200)),
       ("\u9274\u5b9d\u767e\u4ef6", 'ident', 100, ('yuan', 5000)),
       ("\u5143\u5a74\u4e4b\u5883", 'tier', 20, ('yuan', 8000)),
       ("\u6e21\u52ab\u98de\u5347", 'tier', 40, ('yuan', 50000)),
       ("\u5854\u5c42\u4e94\u5341", 'tw', 50, ('yuan', 3000)),
       ("\u79d8\u5883\u5341\u901a", 'dg', 10, ('pill', "\u6d17\u9ad3\u4e39", 20)),
       ("\u4e09\u5341\u56fe BOSS", 'boss', 30, ('yuan', 20000)),
       ("\u62fe\u5f97\u9996\u4e39", 'pillget', 1, ('yuan', 40)),
       ("\u521d\u6b21\u6dec\u4f53", 'quench', 1, ('yuan', 40)),
       ("\u6d3b\u52a8\u4e09\u5341\u6b21", 'lot', 30, ('yuan', 300)),
       ("\u6d3b\u52a8\u767e\u6b21", 'lot', 100, ('pill', "\u500d\u7387\u4e39", 3))]
DAILY = [("\u4eca\u65e5\u65a9\u5996 60", 'kills', 60, ('yuan', 120)),
         ("\u4eca\u65e5\u7206\u4e39 30", 'drops', 30, ('yuan', 150)),
         ("\u4eca\u65e5\u9274\u5b9d 3", 'ident', 3, ('yuan', 100)),
         ("\u4eca\u65e5\u670d\u4e39 15", 'eaten', 15, ('pill', "\u5f15\u6c14\u4e39", 3))]

AFFIX_KD = {'atk': "\u653b\u51fb", 'df': "\u9632\u5fa1", 'hp': "\u6c14\u8840", 'crit': "\u66b4\u51fb\u7387",
            'drain': "\u5438\u8840", 'dmg': "\u4f24\u5bb3\u52a0\u6210"}
AFFIX_DESC = {'atk': "\u76f4\u63a5\u63d0\u9ad8\u653b\u51fb\u529b\uff0c\u6570\u503c\u5373\u65f6\u8ba1\u5165\u89d2\u8272\u9762\u677f",
              'df': "\u76f4\u63a5\u63d0\u9ad8\u9632\u5fa1\u529b\uff0c\u51cf\u4f24\u6309\u9632\u5fa1\u4e0e\u6765\u88ad\u4f24\u5bb3\u7684\u6bd4\u503c\u8ba1\u7b97",
              'hp': "\u76f4\u63a5\u63d0\u9ad8\u6c14\u8840\u4e0a\u9650\uff0c\u6234\u4e0a\u5373\u751f\u6548",
              'crit': "\u63d0\u9ad8\u66b4\u51fb\u6982\u7387\uff0c\u66b4\u51fb\u9020\u6210\u53cc\u500d\u4f24\u5bb3",
              'drain': "\u653b\u51fb\u65f6\u6309\u4f24\u5bb3\u6bd4\u4f8b\u56de\u8840\uff0c\u7eed\u822a\u9760\u5b83",
              'dmg': "\u63d0\u9ad8\u6700\u7ec8\u4f24\u5bb3\u500d\u7387\uff0c\u4e0e\u653b\u51fb\u53e0\u52a0"}
AFFIX_NAME = {}
for _a in AFFIX:
    AFFIX_NAME[_a[0]] = _a[1]

SAVE_KEY = b'DanJie-V081-XiuXian-2026'


def save_code(raw):
    k = SAVE_KEY
    b = bytes(v ^ k[i % len(k)] for i, v in enumerate(raw))
    return 'DJ1:' + base64.b64encode(b).decode() + ':' + ('%08x' % (binascii.crc32(raw) & 0xffffffff))


def save_decode(txt):
    t = txt.strip()
    if not t.startswith('DJ1:'):
        return t.encode('utf-8')
    body, _, crc = t[4:].rpartition(':')
    b = base64.b64decode(body)
    k = SAVE_KEY
    raw = bytes(v ^ k[i % len(k)] for i, v in enumerate(b))
    if ('%08x' % (binascii.crc32(raw) & 0xffffffff)) != crc:
        raise ValueError('save crc')
    return raw


def season_info():
    d = datetime.date.today()
    n = (d - datetime.date(2026, 1, 1)).days // 30 + 1
    end = datetime.date(2026, 1, 1) + datetime.timedelta(days=n * 30)
    return n, ["\u9752\u6728", "\u8d64\u708e", "\u91d1\u6208", "\u7384\u6c34", "\u9ec4\u571f"][(n - 1) % 5], max(0, (end - d).days)

LUN_MAX = 100
LUN_STEP = 25000
GOLD = '#f5cd5f'
SCN = {'tree': "\u5bc6\u6797", 'rock': "\u5ca9\u8c37", 'lava': "\u708e\u539f", 'water': "\u6c34\u6cfd"}
INK = '#e8e4d8'
DIM = '#8e8e88'
F = 'Microsoft YaHei'


def fmts(v):
    s = fmtn(v)
    if '\u00d710^' in s:
        m, e = s.split('\u00d710^')
        return '%s\u00d710^%s' % (('%.1f' % float(m)).rstrip('0').rstrip('.'), e)
    return s


def fmtn(v):
    try:
        iv = int(v)
    except Exception:
        iv = None
    if iv is not None:
        av = iv if iv >= 0 else -iv
        if av > 10 ** 300:
            sg = str(av)
            e = len(sg) - 1
            m = sg[0] + '.' + (sg[1:3] if len(sg) > 2 else sg[1:2])
            return ('-' if iv < 0 else '') + m + '\u00d710^' + str(e)
    try:
        v = float(v)
    except Exception:
        return str(v)
    if v != v or v in (float('inf'), float('-inf')):
        return '\u65e0\u91cf'
    neg = v < 0
    v = abs(v)
    if v < 10000:
        out = str(int(v))
    else:
        out = str(int(v))
        for unit, base in (("\u9ad8\u51fa", 1e152), ("\u5468\u5e7f", 1e148), ("\u4f3a\u5bdf", 1e144),
                           ("\u595a\u5a46\u7f57", 1e140), ("\u6bd7\u7779\u7f57", 1e136), ("\u4e09\u672b\u8036", 1e132),
                           ("\u98a0\u5012", 1e128), ("\u5f02\u8def", 1e124), ("\u4e00\u6301", 1e120),
                           ("\u79f0\u91cf", 1e116), ("\u6bd7\u5a46\u5e95", 1e112), ("\u6bd7\u7d20\u9640", 1e108),
                           ("\u6bd7\u76db\u4f3d", 1e104), ("\u6bd7\u8d61\u5a46", 1e100), ("\u56a9\u50e7\u4f3d", 1e96),
                           ("\u6bd7\u5a46\u8bc3", 1e92), ("\u963f\u520d\u5a46", 1e88), ("\u9891\u8dcb\u7f57", 1e84),
                           ("\u77dc\u7faf\u7f57", 1e80), ("\u9891\u5a46\u7f57", 1e76),
                           ("\u5927\u6570", 1e72), ("\u65e0\u91cf", 1e68), ("\u4e0d\u53ef\u601d\u8bae", 1e64),
                           ("\u90a3\u7531\u4ed6", 1e60),
                           ("\u963f\u50e7\u7947", 1e56), ("\u6052\u6cb3\u6c99", 1e52), ("\u6781", 1e48), ("\u8f7d", 1e44),
                           ("\u6b63", 1e40), ("\u6da7", 1e36), ("\u6c9f", 1e32),
                           ("\u7a70", 1e28), ("\u79ed", 1e24), ("\u5793", 1e20), ("\u4eac", 1e16),
                           ("\u5146", 1e12), ("\u4ebf", 1e8), ("\u4e07", 1e4)):
            if v >= base and v / base < 10000:
                t = ('%.2f' % (v / base)).rstrip('0').rstrip('.')
                out = t + unit
                break
        else:
            e = int(math.log10(v)) // 4 * 4
            out = '%.2f\u00d710^%d' % (v / (10.0 ** e), e)
    return ('-' if neg else '') + out


def vkey(v):
    n = re.findall('\\d+', v)
    return tuple(int(x) for x in n) if n else (0,)


def _parse_manifest(raw):
    raw = raw.strip().lstrip("\ufeff")
    try:
        o = json.loads(raw)
        if isinstance(o, dict) and 'ver' in o:
            return o
    except Exception:
        pass
    items = []
    for line in raw.splitlines():
        line = line.strip().lstrip("\ufeff")
        if not line:
            continue
        try:
            o = json.loads(line)
        except Exception:
            continue
        msg = o.get('message', '')
        i = msg.find('{')
        if i < 0:
            continue
        try:
            j = json.loads(msg[i:])
        except Exception:
            continue
        if 'ver' in j:
            items.append((o.get('time', 0), j))
    if not items:
        raise RuntimeError("\u4e91\u7aef\u6e05\u5355\u4e3a\u7a7a")
    return max(items, key=lambda kv: kv[0])[1]


def fetch_manifest():
    ex = None
    for u in (UPDATE_URL, UPDATE_URL_ALT, UPDATE_URL_ALT3, UPDATE_URL_ALT2):
        if not u:
            continue
        try:
            raw = urllib.request.urlopen(urllib.request.Request(u, headers=HDR),
                                                         timeout=8).read().decode('utf-8-sig', 'ignore')
            m = _parse_manifest(raw)
            if 'url' in m:
                return m
        except Exception as e:
            ex = e
    raise RuntimeError(ex or "\u4e91\u7aef\u6e05\u5355\u4e3a\u7a7a")


def synth_bgm(path, seed=11, scale=None, base=261.63):
    rate = 22050
    secs = 12.0
    n = int(rate * secs)
    buf = [0.0] * n
    if not scale:
        scale = [0, 3, 5, 7, 10]
    rnd = random.Random(seed)
    t = 0.0
    while t < secs - 1.6:
        deg = scale[rnd.randrange(5)]
        octv = rnd.choice([-12, 0, 0, 12, 12, 24])
        f = base * (2.0 ** ((deg + octv) / 12.0))
        st = int(t * rate)
        dur = int(1.5 * rate)
        vol = 0.22 if octv < 12 else 0.16
        for k in range(dur):
            idx = st + k
            if idx >= n:
                break
            env = math.exp(-3.0 * k / rate)
            w = k / rate
            buf[idx] += vol * env * (math.sin(2 * math.pi * f * w)
                                     + 0.3 * math.sin(4 * math.pi * f * w))
        t += 0.72
    for k in range(n):
        w = k / rate
        buf[k] += 0.05 * math.sin(2 * math.pi * 65.41 * w) + 0.03 * math.sin(2 * math.pi * 98.0 * w)
    try:
        wf = wave.open(path, 'wb')
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        frames = bytearray()
        for v in buf:
            v = max(-1.0, min(1.0, v))
            frames += struct.pack('<h', int(v * 30000))
        wf.writeframes(bytes(frames))
        wf.close()
        return True
    except Exception:
        return False


def synth_sfx(path, f0, f1, dur, kind='tone'):
    rate = 22050
    n = int(rate * dur)
    buf = [0.0] * n
    ph = 0.0
    rnd = random.Random(int(f0))
    for k in range(n):
        t = k / rate
        f = f0 + (f1 - f0) * (k / max(1, n - 1))
        ph += 2 * math.pi * f / rate
        env = math.exp(-5.0 * t / dur)
        v = math.sin(ph)
        if kind == 'noise':
            v = v * 0.5 + rnd.uniform(-1, 1) * 0.6
        elif kind == 'bell':
            v = math.sin(ph) + 0.4 * math.sin(2.01 * ph) + 0.2 * math.sin(3.02 * ph)
        buf[k] = v * env * 0.5
    try:
        wf = wave.open(path, 'wb')
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        frames = bytearray()
        for v in buf:
            v = max(-1.0, min(1.0, v))
            frames += struct.pack('<h', int(v * 26000))
        wf.writeframes(bytes(frames))
        wf.close()
        return True
    except Exception:
        return False


SFX_DEF = {'hit': (520.0, 180.0, 0.09, 'noise'), 'drop': (880.0, 1320.0, 0.12, 'bell'),
           'realm': (330.0, 990.0, 0.5, 'bell'), 'die': (300.0, 60.0, 0.6, 'tone'),
           'coin': (1200.0, 1600.0, 0.08, 'tone'), 'ling': (220.0, 880.0, 0.35, 'bell'),
           'ui': (700.0, 700.0, 0.05, 'tone'), 'lot': (600.0, 1400.0, 0.4, 'bell')}


MK_MS = [(10, 30), (50, 120), (200, 400), (800, 1500)]


def base_power(tier):
    if tier <= 16:
        batk, bdf, bhp = 12 + 2 * tier, 3 + tier, 100 + 45 * tier
    else:
        k = 1.5 ** (tier - 16)
        batk, bdf, bhp = 44 * k, 19 * k, 820 * k
    return int(batk * 9 + bdf * 7 + bhp * 0.45 + tier * 110)


def realm_floor(tier):
    return int(base_power(tier) * (1.4 + 0.05 * tier))


def exp_req(tier):
    return max(1, realm_floor(tier + 1))


def pill_boost(name):
    e = PILLS.get(name, (0, 0, '#fff'))[0]
    if e <= 0:
        return 0.0
    return min(0.03, 0.0012 * math.sqrt(e))


def pill_flat(name):
    e = PILLS.get(name, (0, 0, '#fff'))[0]
    v = math.sqrt(max(1.0, e))
    return max(1, int(v * 0.45)), max(0, int(v * 0.12)), max(2, int(v * 5.0))


def poison_cap(tier):
    return 100 + tier * 50


class Game:
    def __init__(self, shot=False):
        self.shot = shot
        self.root = tk.Tk()
        self.root.title("\u4e39\u52ab " + VER)
        self.root.resizable(False, False)
        self.root.configure(bg='#14110e')
        try:
            sc = min(1.0, (self.root.winfo_screenwidth() - 40.0) / W,
                     (self.root.winfo_screenheight() - 100.0) / H)
        except Exception:
            sc = 1.0
        if '--fit' in sys.argv:
            sc = 0.7
        if sc < 0.65:
            sc = 0.65
        self.sc = round(sc, 4)
        self.cv = tk.Canvas(self.root, width=int(W * self.sc), height=int(H * self.sc),
                            bg='#20261f', highlightthickness=0)
        self.cv.pack()
        self.fit_cv()
        self.keys = set()
        self.mx, self.my = W / 2, CY - 200
        self.scene = 'menu'
        self.frame = 0
        self.sv_key = 'anon'
        self.pending_cloud = None
        if not shot:
            threading.Thread(target=self._fetch_cloud_save, daemon=True).start()
        self.last = time.time()
        self.root.bind('<KeyPress>', self.on_down)
        self.root.bind('<KeyRelease>', self.on_up)
        self.cv.bind('<Motion>', self.on_move)
        self.root.bind('<Button-1>', self.on_click)
        self.root.bind('<MouseWheel>', lambda e: self.wheel(-2 if e.delta > 0 else 2))
        self.root.bind('<Button-4>', lambda e: self.wheel(-2))
        self.root.bind('<Button-5>', lambda e: self.wheel(2))
        self.root.protocol('WM_DELETE_WINDOW', self.quit)
        self.build_menu()
        self.menu_t0 = time.time()
        self.t0 = self.menu_t0
        self.menu_shot = ('--menu' in sys.argv)
        self.map_shot = ('--map' in sys.argv)
        self.eq_shot = ('--eq' in sys.argv)
        self.bag_shot = ('--bag' in sys.argv)
        self.bagdetail_shot = ('--bagdetail' in sys.argv)
        self.lot_shot = ('--lot' in sys.argv)
        self.idle_shot = ('--idle' in sys.argv)
        self.pause_shot = ('--pause' in sys.argv)
        self.net_test = ('--net' in sys.argv)
        self.music_on = True
        self.music_started = False
        self.music_track = 0
        self.music_path = ''
        self.sfx_on = True
        self.guest_on = False
        self.info_shot = ('--mapi' in sys.argv)
        self.task_shot = ('--task' in sys.argv)
        self.pnum_shot = ('--pnum' in sys.argv)
        self.char_shot = ('--char' in sys.argv)
        self.bld_shot = ('--bld' in sys.argv)
        self.appr_shot = ('--appr' in sys.argv)
        self.synth_shot = ('--synth' in sys.argv)
        self.newmap_shot = ('--newmap' in sys.argv)
        self.log_shot = 1 if ('--log' in sys.argv) else 0
        self.fol_shot = ('--folio' in sys.argv)
        self.pillf_shot = ('--pillf' in sys.argv)
        self.dg_shot = ('--dg' in sys.argv)
        self.stat_shot = ('--stat' in sys.argv)
        self.keys_shot = ('--keys' in sys.argv)
        self.upd_test = ('--upd' in sys.argv)
        if '--install' in sys.argv:
            try:
                m = fetch_manifest()
                if vkey(m.get('ver', '')) > vkey(VER) and not FROZEN:
                    data = None
                    for _u in list(m.get('mirrors') or []) + MIRRORS + [m['url']]:
                        try:
                            data = urllib.request.urlopen(urllib.request.Request(_u, headers=HDR),
                                                          timeout=30).read()
                            if len(data) > 2000 and b'VER =' in data:
                                break
                            data = None
                        except Exception:
                            data = None
                    if data is None:
                        raise RuntimeError('all mirrors failed')
                    open(os.path.abspath(__file__), 'wb').write(data)
                    print('installed', m.get('ver'), len(data))
                else:
                    print('no update', m.get('ver'))
            except Exception as ex:
                print('install fail', repr(ex))
            self.root.after(200, self.quit)
        if self.upd_test:
            try:
                m = fetch_manifest()
                cv, lv = vkey(m.get('ver', '')), vkey(VER)
                print('cloud', m.get('ver'), 'local', VER,
                      'newer' if cv > lv else ('older' if cv < lv else 'same'))
            except Exception as ex:
                print('cloud fail', repr(ex))
            self.root.after(200, self.quit)
        if self.shot:
            self.start()
        self.loop()

    def build_menu(self):
        c = self.cv
        c.delete('all')
        c.create_rectangle(0, 0, W, H, fill='#15120e', outline='')
        my = 300
        for i in range(22):
            r = 250 - i * 11
            c.create_oval(W / 2 - r, my - r, W / 2 + r, my + r,
                          outline='#2a2116' if i % 2 else '#241d13')
        c.create_oval(W / 2 - 46, my - 46, W / 2 + 46, my + 46, outline=GOLD, width=3)
        c.create_oval(W / 2 - 40, my - 40, W / 2 + 40, my + 40, fill='#6cba92',
                      outline='#3a785c', width=2)
        c.create_oval(W / 2 - 26, my - 36, W / 2 - 8, my - 18, fill='#a8deb9', outline='')
        for i, nm in enumerate(['#6ec878', '#5aaaf0', '#b478eb']):
            a = -0.85 + i * 0.62
            c.create_oval(W / 2 + 118 * math.cos(a) - 9, my + 118 * math.sin(a) - 9,
                          W / 2 + 118 * math.cos(a) + 9, my + 118 * math.sin(a) + 9,
                          fill=nm, outline='#ffffff')

        c.create_text(W / 2, 118, text="\u4e39\u3000\u52ab", fill=GOLD, font=(F, 42, 'bold'))
        c.create_text(W / 2, 170, text="\u5403\u4e39\u4fee\u4ed9 \u00b7 \u6253\u5b9d\u7206\u4e39", fill=DIM, font=(F, 13))
        c.create_text(W / 2, H - 34, text="\u65b9\u5411\u952e / WASD \u63a7\u5236\u4e3b\u89d2\u3000\u9f20\u6807\u51b3\u5b9a\u6247\u5f62\u89c6\u91ce\u3000\u6253\u602a\u76f4\u63a5\u7206\u4e39",
                      fill='#6e6a62', font=(F, 11))

        self.mkbtn(W / 2 - 110, 396, 220, 42, "\u5f00\u59cb\u6e38\u620f", 'btn_new', self.cmd_new)
        self.mkbtn(W / 2 - 110, 444, 220, 34, "\u68c0\u6d4b\u66f4\u65b0", 'btn_upd', self.check_update)
        self.mkbtn(W / 2 - 110, 524, 220, 34, "\u66f4\u65b0\u65e5\u5fd7", 'btn_log', self.build_log)
        self.mkbtn(W / 2 - 110, 564, 220, 34, "\u9000\u51fa\u6e38\u620f", 'btn_exit', self.quit)
        self.mstat = c.create_text(W / 2, 614, text="\u5f53\u524d " + VER + "\u3000\u53ef\u68c0\u6d4b\u4e91\u7aef\u7248\u672c",
                                   fill='#6e6a62', font=(F, 10), tags=('menu',))
        self.scene = 'menu'

    def menu_stat(self, txt, color='#8fa89a'):
        c = self.cv
        if getattr(self, 'scene', '') != 'menu':
            self.say(txt)
        try:
            c.itemconfigure(self.mstat, text=txt, fill=color)
        except Exception:
            self.mstat = c.create_text(W / 2, 606, text=txt, fill=color,
                                       font=(F, 10), tags=('menu',))

    def check_update(self):
        self.menu_stat("\u6b63\u5728\u8fde\u63a5\u4e91\u7aef\u2026", '#c9a24a')
        threading.Thread(target=self._check_bg, daemon=True).start()

    def _check_bg(self):
        try:
            m = fetch_manifest()
        except Exception as ex:
            msg = "\u4e91\u7aef\u4e0d\u53ef\u7528\uff1a" + str(ex)[:40]
            self.root.after(0, lambda: self.menu_stat(msg, '#c86464'))
            return
        nv = m.get('ver', '')
        self.last_manifest = m
        if vkey(nv) > vkey(VER):
            self.root.after(0, lambda: self._offer(m))
        else:
            self.root.after(0, lambda: self.menu_stat("\u5df2\u662f\u6700\u65b0 " + VER, '#7fae94'))

    def _offer(self, m):
        from tkinter import messagebox
        self.menu_stat("\u53d1\u73b0\u65b0\u7248\u672c " + m.get('ver', ''), '#e8d08a')
        note = m.get('notes', '')
        if messagebox.askyesno("\u68c0\u6d4b\u5230\u65b0\u7248\u672c",
                               "\u4e91\u7aef\u7248\u672c\uff1a%s\n\u672c\u673a\u7248\u672c\uff1a%s\n\n%s\n\n\u7acb\u5373\u4e0b\u8f7d\u5b89\u88c5\u5e76\u91cd\u542f\uff1f"
                               % (m.get('ver', ''), VER, note[:120])):
            self.menu_stat("\u6b63\u5728\u4e0b\u8f7d " + m.get('ver', '') + " \u2026", '#c9a24a')
            threading.Thread(target=self._install_bg, args=(m,), daemon=True).start()

    def _install_bg(self, m):
        urls = list(m.get('mirrors') or []) + MIRRORS + [m.get('url', '')]
        if FROZEN:
            msg = 'frozen EXE: download latest release manually'
            self.root.after(0, lambda: self.menu_stat(msg, '#c86464'))
            return
        dst = os.path.abspath(__file__)
        err = None
        for u in urls:
            if not u:
                continue
            for _try in range(2):
                try:
                    data = urllib.request.urlopen(urllib.request.Request(u, headers=HDR),
                                                  timeout=30).read()
                    if len(data) < 2000 or b'VER =' not in data or b'import tkinter' not in data:
                        raise RuntimeError("\u4e0b\u8f7d\u5185\u5bb9\u5f02\u5e38")
                    _v = b''
                    for _ln in data.split(b'\n')[:40]:
                        if b'VER =' in _ln:
                            _v = _ln.split(b"'")[1].decode('ascii', 'ignore')
                            break
                    if not _v or vkey(_v) < vkey(m.get('ver', '')):
                        raise RuntimeError("\u955c\u50cf\u4ecd\u662f\u65e7\u7248")
                    compile(data, 'danjie', 'exec')
                    with open(dst + '.new', 'wb') as f:
                        f.write(data)
                    os.replace(dst + '.new', dst)
                    self.root.after(0, self._restart)
                    return
                except Exception as ex:
                    err = ex
                    time.sleep(1.0)
        msg = "\u5b89\u88c5\u5931\u8d25\uff1a" + str(err)[:32] + "\uff0c\u8bf7\u5230 GitHub Release \u624b\u52a8\u4e0b\u8f7d"
        self.root.after(0, lambda: self.menu_stat(msg, '#c86464'))

    def _restart(self):
        self.menu_stat("\u5df2\u66f4\u65b0\u4e3a " + self.last_manifest.get('ver', '') + "\uff0c\u6b63\u5728\u91cd\u542f\u2026", '#7fae94')
        self.root.update()
        time.sleep(0.4)
        try:
            subprocess.Popen([sys.executable] if FROZEN else [sys.executable, os.path.abspath(__file__)], cwd=BASE)
        except Exception:
            pass
        self.quit()

    def build_log(self):
        c = self.cv
        c.delete('all')
        self.scene = 'log'
        self.log_open = None
        self.log_off = getattr(self, 'log_off', 0)
        c.create_rectangle(0, 0, W, H, fill='#15120e', outline='')
        x0, y0 = W / 2 - 320, 70
        c.create_rectangle(x0, y0, x0 + 640, y0 + 500, fill='#100e0a',
                           outline='#8a6b34', width=2, tags=('logp',))
        c.create_text(x0 + 18, y0 + 24, text="\u66f4 \u65b0 \u65e5 \u5fd7", fill=GOLD,
                      font=(F, 18, 'bold'), anchor='w')
        c.create_text(x0 + 622, y0 + 24, text="\u70b9\u6761\u76ee\u770b\u8be6\u60c5\u3000\u6eda\u8f6e\u7ffb\u9875\u3000ESC \u8fd4\u56de", fill='#6e6a62',
                      font=(F, 10), anchor='e')
        vis = 13
        n = len(CHANGELOG)
        self.log_off = max(0, min(max(0, n - vis), self.log_off))
        yy = y0 + 58
        for k in range(vis):
            i = self.log_off + k
            if i >= n:
                break
            v, d = CHANGELOG[i]
            rid = 'logr%d' % i
            c.create_rectangle(x0 + 8, yy - 14, x0 + 632, yy + 16, fill='#100e0a',
                               outline='', tags=('logt', rid))
            c.create_text(x0 + 18, yy, text=v, fill='#e6c069', font=(F, 12, 'bold'),
                          anchor='w', tags=('logt',))
            c.create_text(x0 + 92, yy, text=(d[:40] + "\u2026" if len(d) > 42 else d),
                          fill=DIM, font=(F, 11), anchor='w', tags=('logt',))
            c.tag_bind(rid, '<Button-1>', lambda e, kk=i: self.log_show(kk))
            c.tag_bind(rid, '<Enter>', lambda e, r=rid: c.itemconfigure(r, fill='#221c12'))
            c.tag_bind(rid, '<Leave>', lambda e, r=rid: c.itemconfigure(r, fill='#100e0a'))
            yy += 33
        c.create_text(x0 + 18, y0 + 476, text="\u7b2c %d - %d \u6761\u3000\u5171 %d \u6761"
                      % (self.log_off + 1, min(n, self.log_off + vis), n),
                      fill='#6e6a62', anchor='w', font=(F, 9))
        c.tag_bind('logp', '<Button-1>', lambda e: self.build_menu())

    def log_scroll(self, dv):
        vis = 13
        n = len(CHANGELOG)
        self.log_off = max(0, min(max(0, n - vis), getattr(self, 'log_off', 0) + dv))
        self.build_log()

    def log_show(self, i):
        c = self.cv
        c.delete('logd')
        v, d = CHANGELOG[i]
        c.create_rectangle(60, 56, W - 60, H - 56, fill='#0d0b08', outline='#8a6b34',
                           width=2, tags=('logd',))
        c.create_text(92, 88, text=v + "\u3000\u66f4\u65b0\u8be6\u60c5", fill=GOLD, anchor='w',
                      font=(F, 16, 'bold'), tags=('logd',))
        c.create_text(W - 92, 88, text="\u70b9\u51fb\u4efb\u610f\u5904 / ESC \u8fd4\u56de", fill='#6e6a62', anchor='e',
                      font=(F, 10), tags=('logd',))
        c.create_text(92, 128, text=d, fill='#d6d2c8', anchor='nw', width=W - 190,
                      font=(F, 13), tags=('logd',))
        c.tag_bind('logd', '<Button-1>', lambda e: self.log_close())
        c.tag_raise('logd')
        self.log_open = i

    def log_close(self):
        self.cv.delete('logd')
        self.log_open = None

    def mkbtn(self, x, y, w, h, text, tag, cmd):
        c = self.cv
        rid, tid = tag + '_r', tag + '_t'
        c.create_rectangle(x, y, x + w, y + h, fill='#241d13', outline='#8a6b34',
                           width=2, tags=('menu', rid))
        c.create_text(x + w / 2, y + h / 2, text=text, fill=INK,
                      font=(F, 14, 'bold'), tags=('menu', tid))
        c.tag_bind(rid, '<Button-1>', lambda e: cmd())
        c.tag_bind(tid, '<Button-1>', lambda e: cmd())
        c.tag_bind(rid, '<Enter>', lambda e: c.itemconfigure(rid, fill='#3a2e1a'))
        c.tag_bind(rid, '<Leave>', lambda e: c.itemconfigure(rid, fill='#241d13'))

    def cmd_new(self):
        self.start()

    def start(self):
        self.cv.delete('all')
        self.reset()
        self.load_save()
        self.build_world()
        if getattr(self, 'off_pend', None):
            o = self.off_pend
            self.off_pend = None
            self.yuan += o['yuan']
            for nm2, n2 in o['pills'].items():
                self.inv[nm2] = self.inv.get(nm2, 0) + n2
            self.grow += o['grow']
            self.refresh_stats()
            self.toast("\u79bb \u7ebf \u6536 \u76ca", "\u4e39\u5143 +%s" % fmtn(o['yuan']),
                       "\u79bb\u7ebf %s\u3000\u4e39\u836f %d \u9897" % (o['txt'], sum(o['pills'].values())))
            self.say("\u79bb\u7ebf %s\u3000\u4e39\u5143 +%s\u3000\u4e39\u836f %d \u9897\u3000\u6dec\u4f53 +%.2f%%"
                     % (o['txt'], fmtn(o['yuan']), sum(o['pills'].values()),
                        o['grow'] * 100))
        if getattr(self, 'map_fixed', 0):
            self.map_fixed = 0
            self.say("\u5b58\u6863\u6240\u5728\u5730\u56fe\u6761\u4ef6\u4e0d\u8db3\u3000\u5df2\u9000\u56de\u53ef\u8fdb\u5165\u7684\u6700\u9ad8\u56fe\uff1a%s"
                     % MAPS[self.map_i]['name'])
        self.world_ready = True
        self.bkey = None
        self.scene = 'play'
        self.last = time.time()
        self.t0 = time.time()
        apply_lun_scale(self.lun_n)
        self.refresh_stats()
        self.net_start()
        if not self.shot:
            threading.Thread(target=self.play_ping, daemon=True).start()
        self.save_game()
        self.music_start()

    def reset(self):
        self.tier = 0
        self.pname = "\u65e0\u540d\u6563\u4fee"
        self.sv_key = ''.join(random.choice('0123456789abcdef') for _ in range(10))
        self.exp = 0
        self.poison = 0
        self.hp = 120
        self.maxhp = 120
        self.inv = {}
        self.equip = [None] * 6
        self.yuan = 0
        self.eq_open = False
        self.crit = 0.0
        self.drain = 0.0
        self.dmgk = 0.0
        self.sb = 0.0
        self.kills = 0
        self.mk = {}
        self.mkc = []
        self.drops = 0
        self.eaten = 0
        self.enemies = []
        self.items = []
        self.texts = []
        self.log = []
        self.px, self.py = WORLD_W // 2, WORLD_H // 2
        self.pet_x, self.pet_y = self.px, self.py
        self.aim = -math.pi / 2
        self.atk_timer = 0.0
        self.eat_timer = 0.0
        self.spawn_timer = 0.0
        self.auto_eat = True
        self.break_ready = 0
        self.tgt = None
        self.inv_t = 0.0
        self.combo = 0
        self.combo_t = 0.0
        self.combo_max = 0
        self.combo_win = 0
        self.show_map = False
        self.bag = []
        self.bag_off = 0
        self.bag_detail_i = None
        self.lot_detail_i = -1
        self.bag_open = False
        self.idle = False
        self.shake = 0.0
        self.fx = []
        self.trail = []
        self.stop_t = 0.0
        self.dmg_flash = 0.0
        self.act_t = 0.0
        self.idle_t = 0.0
        self.idle_yuan_t = 0.0
        self.idle_p = 0.0
        self.idle_yuan = 0
        self.idle_pill = 0
        self.map_i = 0
        self.paused = False
        self.save_t = 0.0
        self.grow = 0.0
        self.grow_t = 0.0
        self.fatk = 0
        self.fdf = 0
        self.fhp = 0
        self.ling_on = False
        self.ling_unlocked = False
        self.ling_cd = 0.0
        self.ling_n = 0
        self.ling_kill_n = 0
        self.ach_n = 0
        self.pet_sk = 0.0
        self.crit_buff = 0.0
        self.crit_t = 0.0
        self.guard_t = 0.0
        self.guard_t_val = 0.0
        self.show_lot = False
        self.lot_n = 0
        self.lot_last = []
        self.act_last = {"pill": [], "eq": [], "pet": []}
        self.ev_open = False
        self.show_ev = False
        self.ev_off = 0
        self.appr_sel = None
        self.sea_lot = 0
        self.sea_ling = 0
        self.sea_eat = 0
        self.ling_use = 0
        self.sea_ling_use = 0
        self.ling_n = 0
        self.ling_kill_n = 0
        self.ach_n = 0
        self.sea_pill = 1.0
        self.weak = 0.0
        self.boss_kill = set()
        self.sea_no = season_info()[0]
        self.sea_nm = season_info()[1]
        self.sea_days = 0
        self.sea = 0
        self.sea_kill = 0
        self.sea_boss = 0
        self.sea_dg = 0
        self.sea_tw = 0
        self.sea_bld = 0
        self.sea_mul = 1.1
        self.sea_claim = []
        self.sea_buff = 0.0
        self.sea_t = 0.0
        self.pets = {}
        self.pet = None
        self.pet_cd = 0.0
        self.dg_clear = 0
        self.tw_floor = 0
        self.tw_best = 0
        self.inst = None
        self.show_season = False
        self.sea_off = 0
        self.show_pet = False
        self.show_help = False
        self.show_info = False
        self.show_set = False
        self.bind = dict(DEFAULT_BIND)
        self.show_keys = False
        self.key_act = None
        self.show_task = False
        self.show_char = False
        self.show_appr = False
        self.show_synth = False
        self.synth_sel = []
        self.synth_confirm = None
        self.appr_off = 0
        self.synth_off = 0
        self.appr_result = None
        self.appr_reveal = 0
        self.appr_timer = None
        self.appr_summary = None
        self.appr_summary = None
        self.ddone = []
        self.bdn = []
        self.chat_msgs = []
        self.chat_open = False
        self.chat_entry = None
        self.inbox = []
        self.outq = []
        self.pvp_cd = 0.0
        self.pvp_kill = 0
        self.pvp_dead = 0
        self.pvp_streak = 0
        self.pvp_best = 0
        self.sea_pvp = 0
        self.sea_pvp_kill = 0
        self.sea_chat = 0
        self.ai_bot = []
        self.ai_init()
        self.tqd = []
        self.toasts = []
        self.ident_n = 0
        self.shine_n = 0
        self.pet_up_n = 0
        self.pill_get = 0
        self.mul_n = 0
        self.inv_by = ''
        self.inv_got = 0
        self.lun_pow = 50000.0
        self.bcp = 0
        self.base_full = False
        self.quench_n = 0
        self.sea_op = 0
        self.sea_rk = 0
        self.rank_rows = []
        self.rank_loading = False
        self.rank_t = 0.0
        self.show_rank = False
        self.show_stat = False
        self.show_dg = False
        self.sea_mul_n = 0
        self.sea_mn = 0
        self.sea_rate = 10
        self.sea_dg3 = 0
        self.sea_dg_n = 0
        self.sea_tw_n = 0
        self.tw_clear_n = 0
        self.play_t = 0.0
        self.hsum = 0.0
        self.hsum_t = 0.0
        self.tq_t = 0.0
        self.bld_cd = {}
        self.achd = []
        self.dct = {}
        self.ddate = ''
        self.cone_on = True
        self.cone_st = None
        self.sea_lim = 0
        self.sea_lb = 0
        self.sea_lun = 0
        self.sea_lun_use = 0
        self.sea_zao = 0
        self.lun = 0
        self.lun_n = 0
        self.lun_ok = 0.0
        self.mapi_off = 0
        self.wv_t = 2.0
        self.wv_left = 0
        self.wv_acc = 0.0
        self.wv_n = 25
        self.boss_t = 4.0
        self.say("WASD \u79fb\u52a8 \u00b7 E \u80cc\u5305 \u00b7 K \u5730\u56fe \u00b7 G \u4e39\u56fe \u00b7 H \u6302\u673a \u00b7 \u7a7a\u683c \u6682\u505c")

    def _fetch_cloud_save(self):
        try:
            loc = None
            try:
                loc = json.loads(save_decode(open(SAVE_PATH, encoding='utf-8').read()).decode('utf-8'))
            except Exception:
                loc = None
            if isinstance(loc, dict) and loc.get('sk'):
                self.sv_key = str(loc['sk'])[:16]
            self.pending_cloud = self._load_cloud()
        except Exception:
            self.pending_cloud = None

    def load_save(self):
        if self.shot:
            return
        try:
            loc = json.loads(save_decode(open(SAVE_PATH, encoding='utf-8').read()).decode('utf-8'))
        except Exception:
            loc = None
        if isinstance(loc, dict) and loc.get('sk'):
            self.sv_key = str(loc['sk'])[:16]
        fresh = False
        try:
            fresh = time.time() - os.path.getmtime(SAVE_PATH) < 20
        except Exception:
            fresh = False
        d = None if fresh else getattr(self, 'pending_cloud', None)
        if not isinstance(d, dict):
            d = loc
        elif isinstance(loc, dict) and safe_float(loc.get('ts', 0)) > safe_float(d.get('ts', 0)):
            d = loc
        if not isinstance(d, dict):
            return
        try:
            self.tier = max(0, min(len(REALM) - 1, safe_int(d.get('tier', 0))))
            self.pname = str(d.get('name') or "\u65e0\u540d\u6563\u4fee")[:8]
            try:
                gap0 = time.time() - safe_float(d.get('ts') or 0)
            except Exception:
                gap0 = 0.0
            if gap0 > 180:
                gap0 = min(gap0, 8 * 3600)
                lvl = max(0, min(len(MAPS) - 1, safe_int(d.get('map') or 0)))
                pn = min(40, int(gap0 / 300))
                pills = {}
                for _k in range(pn):
                    nm2 = roll_pill(lvl)
                    pills[nm2] = pills.get(nm2, 0) + 1
                self.off_pend = {'yuan': int(gap0 * (0.25 + 0.01 * min(lvl, 57))),
                                 'pills': pills,
                                 'grow': min(0.05, gap0 * 0.0000012),
                                 'txt': "%d\u65f6%d\u5206" % (gap0 // 3600, (gap0 % 3600) // 60)}
            if d.get('sk'):
                self.sv_key = str(d.get('sk'))[:16]
            self.exp = max(0, safe_int(d.get('exp', 0)))
            self.poison = max(0, min(poison_cap(self.tier), safe_int(d.get('poison', 0))))
            self.inv = {}
            if isinstance(d.get('inv'), dict):
                for k, v in d['inv'].items():
                    if k in PILLS or k == "\u6dec\u4f53\u4e39":
                        iv = min(PILL_CAP, safe_int(v, 0, 0))
                        if iv > 0:
                            self.inv[k] = iv
            bd = d.get('bd')
            if isinstance(bd, dict):
                for a in DEFAULT_BIND:
                    v = bd.get(a)
                    if isinstance(v, str) and len(v) == 1 and v.isalnum():
                        self.bind[a] = v.lower()
            self.yuan = max(0, safe_int(d.get('yuan', 0), 0, 0))
            self.kills = safe_int(d.get('kills', 0), 0, 0)
            self.drops = safe_int(d.get('drops', 0), 0, 0)
            self.eaten = safe_int(d.get('eaten', 0), 0, 0)
            self.grow = max(0.0, safe_float(d.get('grow', 0)))
            self.fatk = max(0, safe_int(d.get('fa', 0)))
            self.fdf = max(0, safe_int(d.get('fd', 0)))
            self.fhp = max(0, safe_int(d.get('fh', 0)))
            self.ling_on = bool(d.get('lg', 0))
            self.ling_unlocked = bool(d.get('lu', 0)) or self.ling_on
            self.ling_use = 1 if self.ling_unlocked else 0
            self.sea_ling_use = max(0, safe_int(d.get('slu', 0)))
            self.ling_n = max(0, safe_int(d.get('ln', 0)))
            self.ling_kill_n = max(0, safe_int(d.get('lkn', 0)))
            self.ach_n = max(0, safe_int(d.get('an', 0)))
            self.lot_n = max(0, safe_int(d.get('lot', 0)))
            self.act_last = {}
            for _m in self.act_meta():
                self.act_last[_m[0]] = []
            _raw_act = d.get('act')
            if isinstance(_raw_act, dict):
                for _m in self.act_meta():
                    _av = _raw_act.get(_m[0])
                    if isinstance(_av, list):
                        self.act_last[_m[0]] = [str(_x)[:80] for _x in _av if _x is not None][-6:]
            self.boss_kill = set(clean_ids(d.get('boss'), len(MAPS)))
            self.map_i = max(0, min(len(MAPS) - 1, safe_int(d.get('map', 0))))
            self.bag = [clean_eq(it) for it in d.get('bag', []) if isinstance(it, dict)][:BAG_CAP]
            eq = [clean_eq(it) if isinstance(it, dict) else None for it in d.get('equip', [])]
            self.equip = (eq + [None] * 6)[:6]
            for _ei, _it in enumerate(self.equip):
                if _it and _it.get('slot') != _ei:
                    _ej = _it['slot']
                    if self.equip[_ej] is None:
                        self.equip[_ej] = _it
                        self.equip[_ei] = None
                    else:
                        _it['slot'] = _ei
            self.sea_no = safe_int(d.get('sea_no', 0)) or season_info()[0]
            self.sea = max(0, safe_int(d.get('sea', 0)))
            self.sea_kill = max(0, safe_int(d.get('sea_kill', 0)))
            self.sea_boss = max(0, safe_int(d.get('sea_boss', 0)))
            self.sea_dg = max(0, safe_int(d.get('sea_dg', 0)))
            self.sea_tw = max(0, safe_int(d.get('sea_tw', 0)))
            self.sea_lim = max(0, safe_int(d.get('sea_lim', 0)))
            self.sea_lb = max(0, safe_int(d.get('sea_lb', 0)))
            self.sea_bld = max(0, safe_int(d.get('sea_bld', 0)))
            self.sea_lun = max(0, safe_int(d.get('sea_lun', 0)))
            self.sea_lun_use = max(0, safe_int(d.get('sea_lun_use', 0)))
            self.sea_mul_n = max(0, safe_int(d.get('smn', 0)))
            self.sea_lot = max(0, safe_int(d.get('slot', 0)))
            self.sea_ling = max(0, safe_int(d.get('slg', 0)))
            self.sea_eat = max(0, safe_int(d.get('seat', 0)))
            self.sea_zao = max(0, safe_int(d.get('sea_zao', 0)))
            _sdn = d.get('sdn', None)
            self.sea_dg_n = max(0, safe_int(_sdn if _sdn is not None else d.get('sea_dg', 0)))
            _stn = d.get('stn', None)
            self.sea_tw_n = max(0, safe_int(_stn if _stn is not None else d.get('sea_tw', 0)))
            self.sea_dg = self.sea_dg_n
            self.sea_tw = self.sea_tw_n
            self.tw_clear_n = max(0, safe_int(d.get('tcn', 0)))
            self.sea_pvp = max(0, safe_int(d.get('sea_pvp', 0)))
            self.sea_pvp_kill = max(0, safe_int(d.get('sea_pvp_kill', 0)))
            self.sea_chat = max(0, safe_int(d.get('sea_chat', 0)))
            self.pvp_kill = max(0, safe_int(d.get('pk', 0)))
            self.pvp_dead = max(0, safe_int(d.get('pd', 0)))
            self.pvp_streak = max(0, safe_int(d.get('ps', 0)))
            self.pvp_best = max(0, safe_int(d.get('pb', 0)))
            self.lun = max(0, safe_int(d.get('lun', 0)))
            self.lun_n = max(0, safe_int(d.get('lun_n', 0)))
            self.sea_claim = clean_ids(d.get('sea_claim'), len(SEA_ACH))
            self.pets = {}
            _pv = d.get('pets')
            if isinstance(_pv, dict):
                for k, v in _pv.items():
                    if k in [x[0] for x in PETS]:
                        self.pets[k] = safe_int(v, 1, 1, 20)
            self.pet = d.get('pet') if d.get('pet') in self.pets else (list(self.pets)[0] if self.pets else None)
            self.dg_clear = max(0, safe_int(d.get('dgc', 0)))
            self.tw_best = max(0, safe_int(d.get('tw', 0)))
            self.tqd = clean_str_list(d.get('tqd'), 64)
            self.combo_max = max(0, safe_int(d.get('cm', 0), 0, 0))
            self.combo_win = max(0, safe_int(d.get('cw', 0), 0, 0))
            self.ident_n = safe_int(d.get('ident', 0), 0, 0)
            self.shine_n = max(0, safe_int(d.get('shn', 0)))
            self.pet_up_n = max(0, safe_int(d.get('pun', 0)))
            self.quench_n = max(0, safe_int(d.get('qn', 0)))
            self.pill_get = max(0, safe_int(d.get('pg', 0)))
            self.mul_n = max(0, safe_int(d.get('mn', 0)))
            self.inv_by = str(d.get('inb') or '')[:8]
            self.inv_got = max(0, safe_int(d.get('ing', 0)))
            try:
                _lp = safe_int(d.get('lp', 50000) or 50000)
            except Exception:
                _lp = 50000
            self.lun_pow = max(50000, _lp)
            self.bcp = max(0, safe_int(d.get('bcp', 0) or 0))
            self.break_ready = max(0, min(5, safe_int(d.get('brk', 0))))
            self.sea_op = max(0, safe_int(d.get('sop', 0)))
            self.sea_rk = max(0, safe_int(d.get('srk', 0)))
            self.play_t = max(0.0, safe_float(d.get('play', 0)))
            self.idle_t = max(0.0, safe_float(d.get('it', 0)))
            self.idle_yuan = max(0, safe_int(d.get('iy', 0)))
            self.idle_pill = max(0, safe_int(d.get('ip', 0)))
            self.idle_yuan_t = 0.0
            self.tw_floor = max(0, safe_int(d.get('twf', 0)))
            self.achd = clean_str_list(d.get('achd'), 32)
            self.mk = clean_count_map(d.get('mk'), True)
            self.mkc = clean_str_list(d.get('mkc'), 32)
            self.dct = clean_count_map(d.get('dct'), False)
            self.ddate = str(d.get('ddate', ''))
            self.ddone = clean_str_list(d.get('ddone'), 32)
            self.bdn = clean_ids(d.get('bdn'), len(MAPS))
            cfg = d.get('cfg')
            if isinstance(cfg, list) and len(cfg) >= 3:
                self.music_on = bool(cfg[0])
                self.auto_eat = bool(cfg[1])
                self.cone_on = bool(cfg[2])
                if len(cfg) > 3:
                    self.sfx_on = bool(cfg[3])
                if len(cfg) > 4:
                    self.guest_on = bool(cfg[4])
            self.map_fixed = 0
            if MAPS[self.map_i].get('season') and \
                    MAPS[self.map_i]['season'] != season_info()[1]:
                self.map_i = 0
            self.map_fixed = 1 if self.fix_map() else 0
            self.sea_tick()
            self.refresh_stats()
            self.hp = self.maxhp
            m = MAPS[self.map_i]
            self.px, self.py = m['pool']
        except Exception:
            pass

    def save_game(self, sync=False):
        if self.shot or self.scene != 'play':
            return
        d = {'ver': VER, 'tier': self.tier, 'exp': self.exp, 'poison': self.poison,
             'inv': self.inv, 'yuan': self.yuan, 'kills': self.kills,
             'drops': self.drops, 'eaten': self.eaten, 'map': self.map_i,
             'bag': self.bag, 'equip': self.equip, 'grow': self.grow,
             'fa': getattr(self, 'fatk', 0), 'fd': getattr(self, 'fdf', 0),
             'fh': getattr(self, 'fhp', 0), 'lg': 1 if getattr(self, 'ling_on', False) else 0,
             'lu': 1 if getattr(self, 'ling_unlocked', False) else 0,
             'lot': getattr(self, 'lot_n', 0),
             'slot': getattr(self, 'sea_lot', 0),
             'slg': getattr(self, 'sea_ling', 0), 'seat': getattr(self, 'sea_eat', 0),
             'act': {k: list(v) for k, v in getattr(self, 'act_last', {}).items()},
             'boss': sorted(self.boss_kill), 'sea_no': self.sea_no or 0, 'sea': self.sea,
             'qn': self.quench_n, 'pg': self.pill_get, 'sop': self.sea_op, 'srk': self.sea_rk,
             'mn': self.mul_n, 'lp': self.lun_pow, 'bcp': getattr(self, 'bcp', 0), 'brk': self.break_ready,
             'sea_kill': self.sea_kill, 'sea_boss': self.sea_boss, 'sea_dg': self.sea_dg,
             'sea_tw': self.sea_tw, 'sea_claim': self.sea_claim, 'pets': self.pets,
             'pet': self.pet, 'dgc': self.dg_clear, 'tw': self.tw_best,
             'sea_lim': self.sea_lim, 'sea_lb': self.sea_lb,
             'sea_bld': getattr(self, 'sea_bld', 0),
             'sea_lun': getattr(self, 'sea_lun', 0),
             'sea_lun_use': getattr(self, 'sea_lun_use', 0),
             'smn': getattr(self, 'sea_mul_n', 0), 'slu': getattr(self, 'sea_ling_use', 0), 'ln': getattr(self, 'ling_n', 0),
             'lkn': getattr(self, 'ling_kill_n', 0), 'sdn': getattr(self, 'sea_dg_n', 0),
             'stn': getattr(self, 'sea_tw_n', 0), 'tcn': getattr(self, 'tw_clear_n', 0),
             'an': getattr(self, 'ach_n', 0),
             'sea_zao': getattr(self, 'sea_zao', 0),
             'sea_pvp': getattr(self, 'sea_pvp', 0),
             'sea_pvp_kill': getattr(self, 'sea_pvp_kill', 0),
             'sea_chat': getattr(self, 'sea_chat', 0),
             'pk': getattr(self, 'pvp_kill', 0), 'pd': getattr(self, 'pvp_dead', 0),
             'ps': getattr(self, 'pvp_streak', 0),
             'pb': getattr(self, 'pvp_best', 0),
             'lun': getattr(self, 'lun', 0), 'lun_n': getattr(self, 'lun_n', 0),
             'tqd': self.tqd, 'ident': self.ident_n, 'shn': getattr(self, 'shine_n', 0),
             'cm': getattr(self, 'combo_max', 0), 'cw': getattr(self, 'combo_win', 0),
             'pun': getattr(self, 'pet_up_n', 0), 'play': round(self.play_t, 1),
             'it': round(getattr(self, 'idle_t', 0), 1), 'iy': getattr(self, 'idle_yuan', 0), 'ip': getattr(self, 'idle_pill', 0),
             'twf': self.tw_floor, 'achd': self.achd, 'dct': self.dct, 'ddate': self.ddate,
             'ddone': self.ddone, 'bdn': self.bdn, 'name': self.pname, 'sk': self.sv_key, 'bd': dict(self.bind),
             'inb': getattr(self, 'inv_by', ''), 'ing': getattr(self, 'inv_got', 0),
             'mk': self.mk, 'mkc': self.mkc,
             'ts': round(time.time(), 1),
             'cfg': [1 if self.music_on else 0, 1 if self.auto_eat else 0,
                     1 if self.cone_on else 0, 1 if getattr(self, 'sfx_on', True) else 0,
                     1 if getattr(self, 'guest_on', False) else 0]}
        body = save_code(json.dumps(d, ensure_ascii=False).encode('utf-8'))
        try:
            tmp = SAVE_PATH + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                f.write(body)
            os.replace(tmp, SAVE_PATH)
        except Exception:
            pass
        threading.Thread(target=self._save_cloud, args=(body, 6 if sync else 20),
                         daemon=not sync).start()

    def code_invite(self):
        return '%08X' % (binascii.crc32((getattr(self, 'sv_key', '') or 'anon').encode()) & 0xffffffff)

    def inv_url(self, code=None):
        return CLOUD_SAVE + 'danjie_inv_' + (code or self.code_invite())

    def sv_url(self, key=None):
        return CLOUD_SAVE + 'danjie_sv_' + ((key or getattr(self, 'sv_key', '')) or 'anon')

    def _save_cloud(self, body, wait=20):
        try:
            req = urllib.request.Request(self.sv_url(), data=body.encode('utf-8'), method='POST',
                                         headers={'User-Agent': 'curl/8.0', 'Accept': '*/*',
                                                  'Content-Type': 'text/plain'})
            urllib.request.urlopen(req, timeout=wait).read()
        except Exception:
            pass

    def _load_cloud(self, key=None):
        try:
            req = urllib.request.Request(self.sv_url(key) + '/json?poll=1&since=all',
                                         headers=HDR)
            raw = urllib.request.urlopen(req, timeout=5).read().decode('utf-8', 'ignore')
            txt = ''
            best = -1
            for ln in raw.splitlines():
                try:
                    msg = json.loads(ln)
                except Exception:
                    continue
                if msg.get('event') == 'message' and msg.get('message'):
                    tt = float(msg.get('time') or 0)
                    if tt >= best:
                        best = tt
                        txt = msg['message']
            if len(txt) < 20:
                return None
            return json.loads(save_decode(txt).decode('utf-8'))
        except Exception:
            return None

    def music_start(self):
        if not self.music_on or self.music_started:
            return
        self.music_started = True
        threading.Thread(target=self._music_bg, args=(int(getattr(self, 'music_track', 0)),),
                         daemon=True).start()

    def _music_bg(self, tr):
        try:
            tr = max(0, min(2, int(tr)))
            path = BGM_TRACKS[tr]
            self.music_path = path
            if not os.path.exists(path) or os.path.getsize(path) < 10000:
                seed = (11, 23, 37)[tr]
                scale = ([0, 3, 5, 7, 10], [0, 2, 3, 5, 7, 8, 10], [0, 1, 4, 5, 7, 8, 11])[tr]
                base = (261.63, 196.0, 174.61)[tr]
                if not synth_bgm(path, seed, scale, base):
                    self.music_started = False
                    return
            import winsound
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC
                               | winsound.SND_LOOP)
        except Exception:
            self.music_started = False

    def music_switch(self, tr):
        tr = max(0, min(2, int(tr)))
        if tr == getattr(self, 'music_track', 0):
            return
        self.music_track = tr
        if self.music_on:
            self.music_stop()
            self.music_started = False
            self.music_start()

    def sfx(self, nm):
        if not getattr(self, 'sfx_on', True):
            return
        if nm not in SFX_DEF:
            return
        tt = getattr(self, '_sfx_t', None)
        if tt is None:
            tt = self._sfx_t = {}
        now = time.time()
        if now - tt.get(nm, 0) < 0.07:
            return
        tt[nm] = now
        threading.Thread(target=self._sfx_bg, args=(nm,), daemon=True).start()

    def _sfx_bg(self, nm):
        try:
            path = SFX_PATH % nm
            if not os.path.exists(path):
                a = SFX_DEF[nm]
                if not synth_sfx(path, a[0], a[1], a[2], a[3]):
                    return
            import winsound
            winsound.PlaySound(path, winsound.SND_FILENAME)
            self.music_restart()
        except Exception:
            pass

    def music_stop(self):
        try:
            import winsound
            winsound.PlaySound(None, winsound.SND_PURGE)
        except Exception:
            pass

    def music_restart(self):
        try:
            if getattr(self, 'music_on', False) and getattr(self, 'music_path', ''):
                import winsound
                winsound.PlaySound(self.music_path, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
        except Exception:
            pass

    def toggle_music(self):
        self.music_on = not self.music_on
        if self.music_on:
            self.music_started = False
            self.music_start()
            self.say("\u97f3\u4e50 \u5f00")
        else:
            self.music_stop()
            self.say("\u97f3\u4e50 \u5173")

    def net_start(self):
        if self.shot and not getattr(self, 'net_test', False):
            return
        if getattr(self, 'net_ok', False):
            return
        self.net_ok = True
        self.pid = '%05x' % random.randrange(16 ** 5)
        self.peers = {}
        self.net_beat = 0
        self.peer_n = 0
        threading.Thread(target=self.net_loop, daemon=True).start()

    def net_loop(self):
        last = 0.0
        last_pv = 0.0
        while True:
            now = time.time()
            try:
                raw = urllib.request.urlopen(urllib.request.Request(
                    WORLD_URL + '/json?poll=1&since=30s', headers=HDR),
                    timeout=5).read().decode('utf-8', 'ignore')
                for ln in raw.splitlines():
                    try:
                        ev = json.loads(ln)
                        if ev.get('event') != 'message':
                            continue
                        d = json.loads(ev.get('message', '{}'))
                    except Exception:
                        continue
                    if not d.get('id') or d['id'] == self.pid:
                        continue
                    if str(d.get('k') or '') == str(getattr(self, 'sv_key', 'anon')):
                        continue
                    self.peers[d['id']] = {'x': d.get('x', 0), 'y': d.get('y', 0),
                                           'm': d.get('m', 0), 't': time.time(),
                                           'hp': d.get('hp', 0), 'mx': d.get('mx', 1),
                                           'n': str(d.get('n', ''))[:12], 'g': False}
                cut = time.time() - 25
                for k in [k for k, v in self.peers.items() if v['t'] < cut]:
                    self.peers.pop(k, None)
            except Exception:
                pass
            if getattr(self, 'guest_on', False):
                g = None
                try:
                    g = json.loads(urllib.request.urlopen(urllib.request.Request(
                        GUEST_URL, headers=HDR), timeout=4).read().decode('utf-8', 'ignore'))
                except Exception:
                    g = None
                if not g:
                    g = DEFAULT_GUEST
                if g.get('id') and g['id'] != self.pid and \
                        str(g.get('k') or '') != str(getattr(self, 'sv_key', 'anon')):
                    self.peers[g['id']] = {'x': g.get('x', 0), 'y': g.get('y', 0),
                                           'm': g.get('m', 0), 't': time.time(),
                                           'hp': g.get('hp', 0), 'mx': g.get('mx', 1),
                                           'n': str(g.get('n', ''))[:12], 'g': True}
            fresh = time.time() - 20
            self.peer_n = sum(1 for v in self.peers.values()
                              if v.get('m') == self.map_i and v.get('t', 0) >= fresh)
            self.guest_n = sum(1 for v in self.peers.values()
                              if v.get('g') and v.get('m') == self.map_i and v.get('t', 0) >= fresh)
            if now - last_pv > 5.0:
                last_pv = now
                threading.Thread(target=lambda: (self._poll(PVP_URL, 'pvp'), self._poll(CHAT_URL, 'chat')), daemon=True).start()
            while True:
                try:
                    body, u = self.outq.pop(0)
                except Exception:
                    break
                try:
                    urllib.request.urlopen(urllib.request.Request(
                        u, data=body, method='POST',
                        headers={'User-Agent': 'curl/8.0', 'Accept': '*/*'}),
                        timeout=6).read()
                except Exception:
                    pass
            if now - last > 1.0:
                last = now
                pbody = json.dumps({'id': self.pid, 'x': int(self.px),
                                    'y': int(self.py), 'm': self.map_i,
                                    'hp': int(getattr(self, 'hp', 0)),
                                    'mx': int(getattr(self, 'maxhp', 1)),
                                    'k': str(getattr(self, 'sv_key', 'anon'))[:16],
                                    'n': getattr(self, 'pname', '')}).encode()
                try:
                    urllib.request.urlopen(urllib.request.Request(
                        WORLD_URL, data=pbody, method='POST',
                        headers={'User-Agent': 'curl/8.0', 'Accept': '*/*'}),
                        timeout=6).read()
                    self.net_beat += 1
                except Exception:
                    pass
            time.sleep(0.6)

    def _poll(self, url, kind):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(
                url + '/json?poll=1&since=30s', headers=HDR),
                timeout=5).read().decode('utf-8', 'ignore')
        except Exception:
            return
        for ln in raw.splitlines():
            try:
                ev = json.loads(ln)
                if ev.get('event') != 'message':
                    continue
                d = json.loads(ev.get('message', '{}'))
            except Exception:
                continue
            mid = str(ev.get('id', ''))
            if not mid or mid in self.chat_seen:
                continue
            self.chat_seen.add(mid)
            if len(self.chat_seen) > 400:
                self.chat_seen = set(list(self.chat_seen)[-200:])
            self.inbox.append((kind, d))

    def on_remote(self, kind, d):
        if kind == 'chat':
            nm = str(d.get('n', '') or '\u6563\u4fee')[:8]
            tx = str(d.get('m', ''))[:60]
            if d.get('id') == getattr(self, 'pid', '') or not tx:
                return
            self.chat_msgs.append((nm, tx))
            if len(self.chat_msgs) > 40:
                self.chat_msgs = self.chat_msgs[-40:]
            self.say("[\u4e16\u754c] %s\uff1a%s" % (nm[:6], tx[:22]))
            return
        if d.get('to') == getattr(self, 'pid', ''):
            self.pvp_hurt(d)
            return
        if d.get('by') == getattr(self, 'pid', '') and d.get('dead'):
            loot = d.get('loot') or {}
            got = 0
            for k, v in loot.items():
                try:
                    n = int(v)
                except Exception:
                    continue
                if n > 0 and k in PILLS:
                    self.inv[k] = self.inv.get(k, 0) + n
                    got += n
            self.pvp_kill += 1
            self.pvp_streak += 1
            if self.pvp_streak > getattr(self, 'pvp_best', 0):
                self.pvp_best = self.pvp_streak
            self.sea_pvp_kill += 1
            if got > 0:
                self.toast("\u6597 \u6cd5 \u5f97 \u80dc", "%s \u7684\u4e39\u836f\u5f52\u4f60" % str(d.get('n', '\u540c\u4fee'))[:8],
                           "\u5171 %d \u9897" % got)
                self.say("\u6253\u5012 %s\u3000\u6536\u8d70\u4e39\u836f %d \u9897" % (str(d.get('n', '\u540c\u4fee'))[:8], got))
            else:
                self.say("\u6253\u5012 %s\u3000\u5bf9\u65b9\u65e0\u4e39\u53ef\u7206" % str(d.get('n', '\u540c\u4fee'))[:8])
            self.save_game()

    def pvp_hurt(self, d):
        if self.hp <= 0 or getattr(self, 'weak', 0) > 4:
            return
        try:
            dmg = max(1, int(d.get('dmg', 1)))
        except Exception:
            dmg = 1
        if getattr(self, 'guard_t', 0) > 0:
            dmg = max(1, int(dmg * (1 - min(0.8, getattr(self, 'guard_t_val', 0)))))
        self.hp -= dmg
        self.dmg_flash = 0.22
        self.shake = min(16.0, self.shake + 4.0)
        self.pnum(dmg, True)
        nm = str(d.get('by', '') or '\u540c\u4fee')[:8]
        self.say("%s \u5bf9\u4f60\u51fa\u624b\u3000-%s" % (nm, fmtn(dmg)))
        if self.hp <= 0:
            self.pvp_die(str(d.get('from', '')), nm)

    def pvp_die(self, kid, kname):
        loot = {}
        for k, v in list(self.inv.items()):
            if v > 0:
                loot[k] = v
        self.inv = {}
        self.hp = self.maxhp
        self.weak = 6.0
        self.inv_t = 1.6
        self.pvp_dead += 1
        self.pvp_streak = 0
        try:
            self.outq.append((json.dumps({'dead': getattr(self, 'pid', ''), 'by': kid,
                                          'n': self.pname, 'loot': loot}).encode(), PVP_URL))
        except Exception:
            pass
        self.px, self.py = MAPS[self.map_i]['spawn_pt']
        self.pet_x, self.pet_y = self.px, self.py
        self.say("%s \u5c06\u4f60\u6253\u5012\u3000\u4e39\u836f\u5168\u7206\uff08%d \u79cd\uff09\u3000\u539f\u5730\u590d\u6d3b"
                 % (kname or '\u540c\u4fee', len(loot)))
        self.toast("\u88ab \u4eba \u6253 \u5012", (kname or '\u540c\u4fee') + " \u6536\u8d70\u4f60\u7684\u4e39\u836f", "\u539f\u5730\u6ee1\u8840\u590d\u6d3b")
        self.save_game()

    def pvp_dmg(self, k, v, dmg, col='#ffd166', tag=''):
        try:
            self.outq.append((json.dumps({'to': k, 'from': getattr(self, 'pid', ''),
                                          'by': self.pname, 'dmg': dmg}).encode(), PVP_URL))
        except Exception:
            pass
        self.sea_pvp = getattr(self, 'sea_pvp', 0) + 1
        self.spark(v['x'], v['y'], 3, col)
        tid = self.cv.create_text(0, 0, text=((tag + ' ') if tag else '') + fmtn(dmg),
                                  fill=col, font=(F, 10, 'bold'), tags=('game',))
        self.texts.append({'x': v['x'], 'y': v['y'] - 20, 'id': tid, 't': 0.7})

    def on_click(self, e):
        self.act_t = 0.0
        if self.scene != 'play' or self.gl_busy():
            return
        self.mx, self.my = e.x / getattr(self, 'sc', 1), e.y / getattr(self, 'sc', 1)
        self.aim = math.atan2(self.my - CY, self.mx - W // 2)
        self.click_attack()

    def click_attack(self):
        if self.scene != 'play' or self.gl_busy():
            return
        atk = self.stats()[0]
        best = None
        bd = 1e18
        for e in self.enemies:
            if e.get('ai') is None:
                continue
            d = math.hypot(e['x'] - self.px, e['y'] - self.py)
            da = abs((math.atan2(e['y'] - self.py, e['x'] - self.px) - self.aim + math.pi)
                     % (2 * math.pi) - math.pi)
            if da < 0.8 and d < 190 and d < bd:
                bd, best = d, e
        if best is not None:
            base = ((atk - best['tier'] * 2) * (1 + min(0.6, self.combo * 0.03))
                    * (1 + self.dmgk) * random.uniform(0.95, 1.05))
            crit = random.random() < self.crit
            if crit:
                base *= 2
            dmg = max(1, int(base))
            best['hp'] -= dmg
            best['hit'] = 0.15
            best['aggro'] = 1
            best['killer'] = 'player'
            self.sfx('hit')
            self.shake = min(13.0, self.shake + (8.0 if crit else 3.4))
            self.spark(best['x'], best['y'], 5 if crit else 2, '#ffd166' if crit else '#ffe0a0')
            if self.drain > 0 and self.hp < self.maxhp:
                before = self.hp
                self.hp = min(self.maxhp, self.hp + dmg * self.drain)
                self.hsum += self.hp - before
            tid = self.cv.create_text(0, 0, text=fmtn(dmg), fill='#ffd166',
                                      font=(F, 10, 'bold'), tags=('game',))
            self.texts.append({'x': best['x'], 'y': best['y'] - 18, 'id': tid, 't': 0.7})
            return
        self.pvp_attack()

    def pvp_attack(self):
        tgt = None
        for k, v in list(getattr(self, 'peers', {}).items()):
            if v.get('m') != self.map_i:
                continue
            d = math.hypot(v['x'] - self.px, v['y'] - self.py)
            if d > 190:
                continue
            da = abs((math.atan2(v['y'] - self.py, v['x'] - self.px) - self.aim + math.pi)
                     % (2 * math.pi) - math.pi)
            if da > 0.8:
                continue
            if tgt is None or d < tgt[0]:
                tgt = (d, k, v)
        if not tgt:
            return
        atk = self.stats()[0]
        dmg = max(1, int(atk * 0.35 * (1 + self.dmgk) * random.uniform(0.9, 1.1)))
        d, k, v = tgt
        self.pvp_cd = 0.8
        self.sea_pvp += 1
        self.spark(v['x'], v['y'], 3, '#ffd166')
        tid = self.cv.create_text(0, 0, text="\u6597 " + fmtn(dmg), fill='#ff9a6a',
                                  font=(F, 10, 'bold'), tags=('game',))
        self.texts.append({'x': v['x'], 'y': v['y'] - 20, 'id': tid, 't': 0.6})
        try:
            self.outq.append((json.dumps({'to': k, 'from': getattr(self, 'pid', ''),
                                          'by': self.pname,
                                          'dmg': dmg}).encode(), PVP_URL))
        except Exception:
            pass

    def ai_init(self):
        self.ai_bot = []
        for i, (nm, col, pw) in enumerate(AI_DEFS):
            st = {'name': nm, 'col': col, 'pow': pw, 'id': 'ai%d' % i,
                  'map': -1, 'until': time.time() + 3600, 't': 0.0,
                  'bag': {}, 'hint_t': 0.0, 'dead': False, 'respawn': 0.0,
                  'killer': None}
            self.ai_pick(st, True)
            self.ai_bot.append(st)

    def ai_pick(self, st, first=False):
        ok = [k for k, m in enumerate(MAPS)
              if not (m.get('func') or m.get('tower') or m.get('dg') or m.get('season'))
              and m['req'] <= st['pow']]
        if not ok:
            ok = [0]
        if first:
            st['map'] = ok[-1]
        else:
            nxt = [k for k in ok if k > st['map']]
            st['map'] = nxt[0] if nxt else ok[0]
        st['until'] = time.time() + 3600
        st['dead'] = False
        st['respawn'] = 0.0

    def monster_target(self, e):
        cands = [(self.px, self.py, 'player', None)]
        for o in self.enemies:
            if o is not e and o.get('ai') is not None:
                cands.append((o['x'], o['y'], 'ai', o))
        for v in getattr(self, 'peers', {}).values():
            if v.get('m') != self.map_i:
                continue
            if time.time() - v.get('t', 0) > 20:
                continue
            cands.append((v.get('x', self.px), v.get('y', self.py), 'peer', v))
        return min(cands, key=lambda q: math.hypot(e['x'] - q[0], e['y'] - q[1]))

    def ai_update(self):
        if not getattr(self, 'ai_bot', None):
            return
        now = time.time()
        for i, st in enumerate(self.ai_bot):
            if now >= st['until']:
                old = st['map']
                self.ai_pick(st)
                if st['map'] == self.map_i and old != self.map_i:
                    self.say("\u6563\u4fee\u3010%s\u3011\u8f6c\u5230 %s \u5de1\u903b"
                             % (st['name'], MAPS[st['map']]['name']))
            if st['map'] != self.map_i or MAPS[self.map_i].get('tower')                     or MAPS[self.map_i].get('func'):
                continue
            has = None
            for e in self.enemies:
                if e.get('ai') == i:
                    has = e
                    break
            if has is None:
                if now < st.get('respawn', 0.0):
                    continue
                self.ai_spawn(i)
                has = self.enemies[-1]
                st['dead'] = False
                st['respawn'] = 0.0
            if has is None:
                continue
            near = None
            nd = 130.0
            for it in self.items:
                if it['kind'] != 'pill' or now - it.get('t', 0) < 0.1:
                    continue
                if it.get('lock', 0) > now:
                    continue
                dd = math.hypot(it['x'] - has['x'], it['y'] - has['y'])
                if dd < nd:
                    near, nd = it, dd
            if near:
                self.items.remove(near)
                self.cv.delete(near['id'])
                st['bag'][near['name']] = st['bag'].get(near['name'], 0) + max(1, int(near.get('mul', 1)))
            if math.hypot(has['x'] - self.px, has['y'] - self.py) < 130 \
                    and now - st['hint_t'] > 10:
                st['hint_t'] = now
                self.say("\u6563\u4fee\u3010%s\u3011\u5de1\u903b\u4e2d\u3000F \u53ef\u82b1\u4e39\u5143\u4e70\u5b83\u62a2\u6765\u7684\u4e39\u836f" % st['name'])

    def ai_near(self, rad=150):
        for e in self.enemies:
            if e.get('ai') is not None and math.hypot(e['x'] - self.px, e['y'] - self.py) <= rad:
                return e
        return None

    def ai_trade(self):
        e = self.ai_near()
        if e is None:
            return False
        st = self.ai_bot[e['ai']]
        bag = st.get('bag') or {}
        if not bag:
            if math.hypot(e['x'] - self.px, e['y'] - self.py) <= 150:
                self.say("\u6563\u4fee\u3010%s\u3011\u56ca\u4e2d\u6682\u65e0\u4e39\u836f\uff0c\u5148\u8ba9\u5b83\u62a2\u4e00\u9635" % st['name'])
            return True
        price = 20 + 15 * self.mtier()
        k = max(bag, key=lambda v: bag[v])
        left = bag[k]
        n = 1
        while left > 0 and self.yuan >= price * (n + 1) and n < 10:
            n += 1
        n = min(n, left)
        cost = price * n
        if self.yuan < price:
            self.say("\u4e39\u5143\u4e0d\u8db3\u3000\u5411\u6563\u4fee\u4e70\u4e39\u9700 %s\uff08\u6bcf\u9897\uff09" % fmtn(price))
            return True
        self.yuan -= cost
        self.inv[k] = self.inv.get(k, 0) + n
        bag[k] = left - n
        if bag[k] <= 0:
            bag.pop(k, None)
        st['bag'] = bag
        self.say("\u5411\u6563\u4fee\u3010%s\u3011\u4e70\u4e0b %s\u00d7%d\u3000\u4e39\u5143 -%s"
                 % (st['name'], k, n, fmtn(cost)))
        return True

    def merge_piles(self, span=60):
        piles = [it for it in self.items if it['kind'] == 'pill']
        for i, a in enumerate(piles):
            if a not in self.items:
                continue
            for b in piles[i + 1:]:
                if b not in self.items or a['name'] != b['name']:
                    continue
                if math.hypot(a['x'] - b['x'], a['y'] - b['y']) <= span:
                    a['mul'] = max(1, int(a.get('mul', 1))) + max(1, int(b.get('mul', 1)))
                    self.items.remove(b)
                    self.cv.delete(b['id'])

    def pickup_near(self, rad=180):
        self.merge_piles(60)
        it = None
        bd = rad + 1
        for x in self.items:
            if x['kind'] not in ('pill', 'eq'):
                continue
            if x.get('lock', 0) > time.time():
                continue
            d = math.hypot(x['x'] - self.px, x['y'] - self.py)
            if d <= rad and d < bd:
                it, bd = x, d
        if it is None:
            self.gl_sig = None
            return 0
        got = 0
        geq = 0
        units = 0
        if it['kind'] == 'eq':
            self.items.remove(it)
            self.cv.delete(it['id'])
            self.pickup(it)
            geq = 1
            got = 1
        else:
            room = PILL_CAP - self.inv.get(it['name'], 0)
            if room <= 0:
                self.say("\u4e39\u836f\u5df2\u8fbe\u4e0a\u9650 " + fmtn(PILL_CAP))
                return 0
            mul = max(1, int(it.get('mul', 1)))
            take = min(mul, 300, room)
            self.pickup(it, take)
            units = take
            if take < mul:
                it['mul'] = mul - take
            else:
                self.items.remove(it)
                self.cv.delete(it['id'])
            got = 1
        self.gl_sig = None
        if got:
            part = []
            if units:
                part.append("\u4e39\u836f \u00d7%d" % units)
            if geq:
                part.append("\u88c5\u5907 \u00d7%d" % geq)
            self.say("\u62fe\u53d6 " + "\u3000".join(part))
        return got

    def gl_build(self):
        c = self.cv
        self.gl_bg = c.create_rectangle(0, 0, 0, 0, fill='#0b0a08', outline='#3a2e1a',
                                        width=1, tags=('glbox',), state='hidden')
        self.gl_t = c.create_text(0, 0, text="\u9644\u8fd1\u6218\u5229\u54c1",
                                  fill='#c8a04a', anchor='w', font=(F, 10, 'bold'),
                                  tags=('glbox',), state='hidden')
        self.gl_k = c.create_text(0, 0, text="F \u62fe\u53d6", fill='#7fae94', anchor='e',
                                  font=(F, 9), tags=('glbox',), state='hidden')
        self.gl_ln = c.create_line(0, 0, 0, 0, fill='#2e2318', tags=('glbox',), state='hidden')
        self.gl_row = []
        for _ in range(7):
            o = c.create_oval(0, 0, 0, 0, fill='#ffffff', outline='', tags=('glbox',),
                              state='hidden')
            n = c.create_text(0, 0, text='', fill='#ddd5c6', anchor='w', font=(F, 9),
                              tags=('glbox',), state='hidden')
            d = c.create_text(0, 0, text='', fill='#8a8175', anchor='e', font=(F, 8),
                              tags=('glbox',), state='hidden')
            self.gl_row.append([o, n, d])
        self.gl_vis = False

    def gl_hide(self):
        if getattr(self, 'gl_vis', False):
            self.gl_vis = False
            self.gl_sig = None
            for w in [self.gl_bg, self.gl_t, self.gl_k, self.gl_ln] + [w for r in self.gl_row for w in r]:
                self.cv.itemconfigure(w, state='hidden')

    def gl_busy(self):
        for k in ('show_map', 'bag_open', 'eq_open', 'show_help', 'show_info', 'show_set',
                  'show_task', 'show_char', 'show_appr', 'show_rank', 'show_folio',
                  'show_season', 'show_pet', 'show_lot', 'show_ev', 'show_dg', 'show_code',
                  'show_stat', 'show_keys',
                  'show_name'):
            if getattr(self, k, False):
                return True
        return self.scene != 'play'

    def draw_gl(self):
        if not getattr(self, 'gl_row', None):
            self.gl_build()
        if not getattr(self, 'items', None) or self.gl_busy():
            self.gl_hide()
            return
        lst = []
        for it in self.items:
            d = math.hypot(it['x'] - self.px, it['y'] - self.py)
            if d > 180:
                continue
            if it['kind'] == 'pill':
                nm = it['name']
                n = max(1, int(it.get('mul', 1)))
                col = PILLS.get(nm, (0, 0, '#ffffff'))[2]
            else:
                eq = it['eq']
                nm = QUAL[eq['q']][0] + "\u00b7" + EQUIP_N[eq['slot']]
                n = 1
                col = QUAL[eq['q']][1]
            lst.append((d, nm, n, col))
        if not lst:
            self.gl_hide()
            return
        lst.sort(key=lambda t: t[0])
        lst = lst[:7]
        sig = tuple((int(t[0] // 14), t[1], t[2]) for t in lst)
        if sig == getattr(self, 'gl_sig', None) and getattr(self, 'gl_vis', False):
            return
        self.gl_sig = sig
        c = self.cv
        x0 = 14
        x1 = x0 + 188
        y0 = HUD + 12
        hh = 40 + len(lst) * 21
        c.coords(self.gl_bg, x0, y0, x1, y0 + hh)
        c.coords(self.gl_t, x0 + 10, y0 + 15)
        c.coords(self.gl_k, x1 - 10, y0 + 15)
        c.coords(self.gl_ln, x0 + 8, y0 + 28, x1 - 8, y0 + 28)
        for k, (d, nm, n, col) in enumerate(lst):
            yy = y0 + 42 + k * 21
            o, t1, t2 = self.gl_row[k]
            c.coords(o, x0 + 11, yy - 3, x0 + 17, yy + 3)
            c.itemconfigure(o, fill=col, state='normal')
            c.coords(t1, x0 + 25, yy)
            c.itemconfigure(t1, text=(nm + ("\u00d7%d" % n if n > 1 else ''))[:13], state='normal')
            c.coords(t2, x1 - 10, yy)
            c.itemconfigure(t2, text="%d\u4e08" % max(1, int(d / 12.0)), state='normal')
        for k in range(len(lst), 7):
            for w in self.gl_row[k]:
                c.itemconfigure(w, state='hidden')
        for w in (self.gl_bg, self.gl_t, self.gl_k, self.gl_ln):
            c.itemconfigure(w, state='normal')
        if not getattr(self, 'gl_vis', False):
            c.tag_raise('glbox')
        self.gl_vis = True

    def ai_spawn(self, i):
        st = self.ai_bot[i]
        m = MAPS[self.map_i]
        c = self.cv
        x = random.uniform(220, WORLD_W - 220)
        y = random.uniform(220, WORLD_H - 220)
        hp = max(220.0, m['hp'] * 2.0)
        atk = max(9.0, m['atk'] * 1.5)
        e = {'x': x, 'y': y, 'hp': hp, 'max': hp, 'tier': self.mtier(), 'atk': atk,
             'col': st['col'], 'name': st['name'], 'hit': 0, 'r': 18,
             'boss': False, 'ai': i, 'pt': None, 'spd': m['spd'] * 1.15,
             'ang': random.uniform(0, 2 * math.pi)}
        e['body'] = c.create_oval(0, 0, 0, 0, fill=st['col'], outline='#ffffff',
                                  width=2, tags=('game',))
        e['e1'] = c.create_oval(0, 0, 0, 0, fill='#20201e', outline='', tags=('game',))
        e['e2'] = c.create_oval(0, 0, 0, 0, fill='#20201e', outline='', tags=('game',))
        e['bb'] = c.create_rectangle(0, 0, 0, 0, fill='#2b2b2b', outline='', tags=('game',))
        e['b'] = c.create_rectangle(0, 0, 0, 0, fill='#c8463c', outline='', tags=('game',))
        e['nm'] = c.create_text(0, 0, text=st['name'], fill=st['col'],
                                font=(F, 10, 'bold'), tags=('game',))
        self.enemies.append(e)
        c.tag_raise('pl')

    def build_world(self):
        self.tower_now = bool(MAPS[self.map_i].get('tower'))
        self.ghost_on = False
        if not hasattr(self, 'peers'):
            self.peers = {}
        self.me_fixed = False
        self.cone_aim = None
        self.spr_key = None
        self.off_cache = None
        self.nb_key = None
        c = self.cv
        m = MAPS[self.map_i]
        c.create_rectangle(0, 0, W, H, fill=m['bg'], outline='', tags=('game',))
        self.gv = [c.create_line(0, HUD, 0, H, fill=m['grid'], tags=('game',)) for _ in range(24)]
        self.gh = [c.create_line(0, 0, W, 0, fill=m['grid'], tags=('game',)) for _ in range(14)]
        self.decor = []
        rnd = random.Random(100 + self.map_i * 7)
        for i in range(60):
            x = rnd.randint(60, WORLD_W - 60)
            y = rnd.randint(60, WORLD_H - 60)
            r = rnd.randint(14, 34)
            oid = c.create_oval(0, 0, 0, 0, fill=m['dec'], outline='', tags=('game',))
            self.decor.append([x, y, r, oid])

        sc = {'tree': ('#1b2a1a', 24, 46, 30), 'rock': ('#20262e', 16, 52, 30),
              'lava': ('#5c2416', 10, 26, 40),
              'water': ('#183440', 18, 54, 34)}.get(m['scene'], (m['dec'], 14, 34, 60))
        for i in range(sc[3]):
            x = rnd.randint(60, WORLD_W - 60)
            y = rnd.randint(60, WORLD_H - 60)
            r = rnd.randint(sc[1], sc[2])
            oid = c.create_oval(0, 0, 0, 0, fill=sc[0], outline='', tags=('game',))
            self.decor.append([x, y, r, oid])
        self.bld = []
        self.bld_ls = {}
        for x, y, bw, bh, nm in m['build']:
            sh = c.create_rectangle(0, 0, 0, 0, fill='#0c0b08', outline='', tags=('game',))
            rid = c.create_rectangle(0, 0, 0, 0, fill=m['bld'], outline=m['edge'],
                                     width=2, tags=('game',))
            rf = c.create_polygon(0, 0, 0, 0, 0, 0, fill=m['roof'], outline=m['edge'],
                                  tags=('game',))
            dr = c.create_rectangle(0, 0, 0, 0, fill=m['door'], outline=m['edge'],
                                    tags=('game',))
            pl = c.create_rectangle(0, 0, 0, 0, fill='#12100c', outline=m['edge'],
                                    tags=('game',))
            tid = c.create_text(0, 0, text=nm, fill=m['ink'], font=(F, 11, 'bold'),
                                tags=('game',))
            self.bld.append((x, y, bw, bh, sh, rid, rf, dr, pl, tid))
        self.bld_nm = [nm for x, y, bw, bh, nm in m['build']]
        self.fhint = c.create_text(-400, -400, text='', fill='#ffe9a8', font=(F, 12, 'bold'),
                                   tags=('game',))
        kx, ky = m['spawn_pt']
        self.spring_xy = (kx, ky)
        self.spring = [c.create_oval(0, 0, 0, 0, outline='#b06ae0', width=2, dash=(4, 4),
                                     tags=('game',)),
                       c.create_text(0, 0, text=m['mob'][0] + "\u5996\u6c14\u6cc9", fill='#c9a2f0',
                                     font=(F, 10, 'bold'), tags=('game',))]
        self.spring_state = True
        self.pghost = [c.create_oval(0, 0, 0, 0, outline='#5aaaf0', width=2, tags=('game',))
                       for _ in range(6)]
        self.pghost_t = [c.create_text(0, 0, text='', fill='#8ec8f0', font=(F, 9),
                                       tags=('game',)) for _ in range(6)]
        if m.get('tower'):
            for it in self.spring:
                c.itemconfigure(it, state='hidden')
            self.spring_state = False
        px, py = m['pool']
        self.pool_id = c.create_oval(0, 0, 0, 0, outline='#c8a04a', width=2, dash=(6, 6),
                                     tags=('game',))
        self.pool_xy = (px, py)
        if m.get('tower') or m.get('func'):
            c.itemconfigure(self.pool_id, state='hidden')
        self.boss_pt = m['boss_pt']

        c.create_rectangle(0, 0, W, HUD, fill='#14110e', outline='', tags=('game',))
        c.create_line(0, HUD, W, HUD, fill='#6a4b2a', width=2, tags=('game',))
        c.create_text(20, 26, text="\u4e39\u52ab " + VER, fill=GOLD, anchor='w',
                      font=(F, 20, 'bold'), tags=('game',))
        self.t_realm = c.create_text(20, 58, text='', fill=INK, anchor='w',
                                     font=(F, 15, 'bold'), tags=('game',))
        c.create_text(20, 88, text="\u5883\u754c", fill=DIM, anchor='w', font=(F, 10), tags=('game',))
        c.create_rectangle(66, 82, 306, 92, fill='#2f2b26', outline='', tags=('game',))
        self.bar_exp = c.create_rectangle(66, 82, 66, 92, fill='#6ec878', outline='', tags=('game',))
        self.t_exp = c.create_text(316, 87, text='', fill=DIM, anchor='w', font=(F, 10), tags=('game',))

        c.create_text(430, 88, text="\u4e39\u6bd2", fill=DIM, anchor='w', font=(F, 10), tags=('game',))
        c.create_rectangle(476, 82, 646, 92, fill='#2f2b26', outline='', tags=('game',))
        self.bar_p = c.create_rectangle(476, 82, 476, 92, fill='#c89646', outline='', tags=('game',))
        self.t_p = c.create_text(656, 87, text='', fill=DIM, anchor='w', font=(F, 10), tags=('game',))
        self.t_warn = c.create_text(790, 87, text='', fill='#e66e5f', anchor='w',
                                    font=(F, 10, 'bold'), tags=('game',))

        self.t_stat = c.create_text(1180, 20, text='', fill=DIM, anchor='e', font=(F, 10), tags=('game',))
        c.create_text(560, 38, text="\u6c14\u8840", fill=DIM, anchor='w', font=(F, 10), tags=('game',))
        c.create_rectangle(606, 32, 816, 46, fill='#2f2b26', outline='', tags=('game',))
        self.bar_h = c.create_rectangle(606, 32, 606, 46, fill='#c8463c', outline='', tags=('game',))
        self.t_h = c.create_text(826, 39, text='', fill=INK, anchor='w', font=(F, 10), tags=('game',))
        self.t_atk = c.create_text(1180, 44, text='', fill=INK, anchor='e',
                                   font=(F, 11, 'bold'), tags=('game',))

        px0 = W - 300
        c.create_rectangle(px0, HUD + 8, W - 12, HUD + 168, fill='#17140f', outline='#4a3826',
                           tags=('game', 'evbox'))
        c.create_text(px0 + 12, HUD + 22, text="\u6389\u843d\u4e0e\u4e8b\u4ef6\uff08\u70b9\u51fb\u770b\u5168\u90e8\uff09", fill='#d0a878',
                      anchor='w', font=(F, 10, 'bold'), tags=('game', 'evbox'))
        c.tag_bind('evbox', '<Button-1>', lambda e: self.toggle_events())
        self.log_items = [c.create_text(px0 + 12, HUD + 46 + i * 20, text='', fill='#d6d2c8',
                                        anchor='w', font=(F, 9), tags=('game',)) for i in range(6)]

        self.box_value = {}
        bx0, by0, bx1, by1 = 216, HUD + 12, 466, HUD + 188
        c.create_rectangle(bx0, by0, bx1, by1, fill='#17140f', outline='#4a3826',
                           tags=('game', 'powbox'))
        c.create_text(bx0 + 12, by0 + 18, text="\u6218\u529b\u4e0e\u7ecf\u6d4e", fill='#d0a878',
                      anchor='w', font=(F, 10, 'bold'), tags=('game', 'powbox'))
        box_labels = {'pow': "\u6218\u529b", 'atk': "\u653b\u51fb", 'df': "\u9632\u5fa1", 'mh': "\u6c14\u8840", 'crit': "\u66b4\u51fb", 'drain': "\u5438\u8840", 'dmg': "\u589e\u4f24", 'yuan': "\u4e39\u5143", 'kills': "\u51fb\u6740", 'drops': "\u7206\u4e39", 'eaten': "\u670d\u4e39", 'pill': "\u4e39\u836f", 'bag': "\u80cc\u5305", 'eq': "\u88c5\u5907"}
        box_rows = (('pow', 'yuan'), ('atk', 'kills'), ('df', 'drops'), ('mh', 'eaten'), ('crit', 'pill'), ('drain', 'bag'), ('dmg', 'eq'))
        for i, (lk, rk) in enumerate(box_rows):
            yy = by0 + 44 + i * 17
            c.create_text(bx0 + 12, yy, text=box_labels[lk], fill=DIM, anchor='w',
                          font=(F, 9), tags=('game', 'powbox'))
            c.create_text(bx0 + 126, yy, text=box_labels[rk], fill=DIM, anchor='w',
                          font=(F, 9), tags=('game', 'powbox'))
            self.box_value[lk] = c.create_text(bx0 + 56, yy, text='', fill=INK, anchor='w',
                                               font=(F, 9), tags=('game', 'powbox'))
            self.box_value[rk] = c.create_text(bx0 + 170, yy, text='', fill=INK, anchor='w',
                                               font=(F, 9), tags=('game', 'powbox'))
        self.t_powrule = c.create_text(bx0 + 12, by1 - 10,
            text="\u6218\u529b=\u653bx9+\u9632x7+\u8840x0.45", fill='#6e6a72', anchor='w',
            font=(F, 8), tags=('game', 'powbox'))

        self.hud_cache = {}
        self.off_cache = None

        c.create_rectangle(1030, 56, 1180, 64, fill='#2f2b26', outline='', tags=('game',))
        self.bar_c = c.create_rectangle(1030, 56, 1030, 64, fill='#8ac2f0', outline='', tags=('game',))
        self.t_combo = c.create_text(1180, 42, text='', fill='#8ac2f0', anchor='e',
                                     font=(F, 11, 'bold'), tags=('game',))
        self.t_idle = c.create_text(1180, 84, text='', fill='#8ad0b0', anchor='e',
                                    font=(F, 10, 'bold'), tags=('game',))
        self.n_cache = {}
        self.t_hint = c.create_text(20, H - 16,
                                    text="WASD \u79fb\u52a8 \u00b7 F \u62fe\u4e39/\u4e70\u4e39/\u5efa\u7b51 \u00b7 O \u89d2\u8272 \u00b7 J \u4efb\u52a1 \u00b7 Y \u9274\u5b9a \u00b7 \u5e95\u680f\u53ef\u70b9\u6309\u94ae",
                                    fill=DIM, anchor='w', font=(F, 10), tags=('game',))
        self.t_pills = c.create_text(20, H - 50, text='', fill=GOLD, anchor='w', font=(F, 10), tags=('game',))

        self.cone = c.create_polygon(0, 0, 0, 0, 0, 0, fill='', outline='#b9a05a',
                                     width=1, tags=('game',))
        self.cone_arc = c.create_line(*([0, 0] * 21), fill='#7d6a3a', smooth=True, tags=('game',))
        self.p_shadow = c.create_oval(0, 0, 0, 0, fill='#161616', outline='',
                                      tags=('game', 'pl'))
        self.p_aura = c.create_oval(0, 0, 0, 0, outline=GOLD, width=3, tags=('game', 'pl'))
        self.p_body = c.create_oval(0, 0, 0, 0, fill='#6cba92', outline='#3a785c',
                                    width=2, tags=('game', 'pl'))
        self.p_hi = c.create_oval(0, 0, 0, 0, fill='#a8deb9', outline='', tags=('game', 'pl'))
        self.t_inst = c.create_text(W // 2, HUD + 14, text='', fill='#f0a94c',
                                    font=(F, 10, 'bold'), tags=('game',))
        pcol = '#e8a0c0'
        for pn, pc, pk, pp in PETS:
            if pn == self.pet:
                pcol = pc
        self.pet_id = c.create_oval(-140, -140, -120, -120, fill=pcol, outline='#ffffff',
                                   width=1, tags=('game',))
        self.pet_tid = c.create_text(0, 0, text=(self.pet or ''), fill=pcol,
                                     font=(F, 9, 'bold'), tags=('game',))
        if not self.pet:
            c.itemconfigure(self.pet_id, state='hidden')
            c.itemconfigure(self.pet_tid, state='hidden')
        self.fl2 = [c.create_line(-10, -10, -10, -10, fill='#c8463c', width=6,
                                  tags=('game', 'fl2')) for _ in range(4)]
        self.mb = {}
        for k in ('l', 'r', 't', 'b'):
            self.mb[k] = c.create_line(-2000, -2000, -2000, -2000, fill='#c8a04a', width=5,
                                       tags=('game', 'mb'))
        for k in ('ol', 'or', 'ot', 'ob'):
            self.mb[k] = c.create_rectangle(-2000, -2000, -2000, -2000, fill='#0b0d10',
                                            outline='', tags=('game', 'mb'))
        self.bkey = None
        self.draw_btns()
        self.draw_actbar()

    def spark(self, x, y, n, col):
        if len(self.fx) > 44:
            return
        c = self.cv
        for _ in range(n):
            a = random.uniform(0, 2 * math.pi)
            sp = random.uniform(70, 240)
            oid = c.create_oval(-2000, -2000, -2000, -2000, fill=col, outline='',
                                tags=('game',))
            self.fx.append({'id': oid, 'x': x, 'y': y, 'vx': math.cos(a) * sp,
                            'vy': math.sin(a) * sp, 't': random.uniform(0.16, 0.32)})

    def say(self, s):
        if getattr(self, '_silent', False):
            return
        self.log.insert(0, s)
        del self.log[60:]

    def near_bld(self, rad=78):
        key = (int(self.px // 24), int(self.py // 24), self.map_i, rad)
        if getattr(self, 'nb_key', None) == key:
            return getattr(self, 'nb_val', None)
        self.nb_key = key
        best = None
        bd = 1e9
        for b, nm in zip(self.bld, getattr(self, 'bld_nm', [])):
            cx = min(max(self.px, b[0]), b[0] + b[2])
            cy = min(max(self.py, b[1]), b[1] + b[3])
            d = math.hypot(self.px - cx, self.py - cy)
            if d < bd:
                bd = d
                best = nm
        self.nb_val = best if bd <= rad else None
        return self.nb_val

    def bld_tip(self, nm):
        for k, v in BLD_ACT:
            if k in nm:
                return v
        return "\u6253\u5750\u7597\u4f24"

    def mtier(self):
        return MAPS[self.map_i].get('ti', self.map_i)

    def bld_use(self):
        self.sea_bld = getattr(self, 'sea_bld', 0) + 1

    def newbie_mul(self, nm):
        if self.lun_n > 0 or self.mul_n >= 5:
            self.say("%s\u3000\u65b0\u624b\u4f9b\u5949\u5df2\u9886\u5b8c\uff08\u9650\u9996\u8f6e\u8f6e\u56de\u524d\uff0c\u670d\u6ee1 5 \u9897\u4e3a\u6b62\uff09" % nm)
            return
        self.inv["\u500d\u7387\u4e39"] = self.inv.get("\u500d\u7387\u4e39", 0) + 1
        self.bld_cd[nm] = 150.0
        self.bld_use()
        self.say("%s\u3000\u53d6\u5230\u3010\u500d\u7387\u4e39\u3011\u00d71\u3000\u670d\u4e0b\u6389\u843d\u500d\u7387 +1\uff08\u5df2\u670d %d \u9897\uff0c\u5f53\u524d x%.0f\uff09"
                 % (nm, self.mul_n, self.rate()))

    def sig_act(self, nm, kd):
        t = self.mtier()
        if kd == 'stat':
            g = 0.0015
            self.grow += g
            self.refresh_stats()
            self.bld_cd[nm] = 45.0
            self.bld_use()
            self.say("%s\u3000\u53c2\u609f\uff1a\u57fa\u7840\u5c5e\u6027 +%.2f%%" % (nm, g * 100))
        elif kd == 'heal':
            g = max(1, int(self.maxhp * 0.4))
            self.hp = min(self.maxhp, self.hp + g)
            self.pnum(g, False)
            self.bld_cd[nm] = 40.0
            self.say("%s\u3000\u7597\u4f24\uff1a\u6c14\u8840 +%s" % (nm, fmtn(g)))
        elif kd == 'pill':
            pill = roll_pill(t)
            self.inv[pill] = self.inv.get(pill, 0) + 1
            self.bld_cd[nm] = 90.0
            self.bld_use()
            self.say("%s\u3000\u91c7\u5f97\u3010%s\u3011\u00d71" % (nm, pill))
        elif kd == 'loot':
            g = 20 + 12 * t
            self.yuan += g
            self.bld_cd[nm] = 90.0
            self.bld_use()
            self.say("%s\u3000\u638f\u51fa\u4e39\u5143 +%s" % (nm, fmtn(g)))
        elif kd == 'trial':
            if self.inst:
                self.say("%s\uff1a\u6b63\u5728\u526f\u672c\u4e2d\uff0c\u5148\u51fa\u526f\u672c" % nm)
                return
            mm = MAPS[self.map_i]
            for _ in range(2):
                e = self.spawn_at(self.px + random.uniform(-90, 90),
                                  self.py + random.uniform(-90, 90), "\u8bd5\u70bc\u5080",
                                  '#c88a5a', max(20, int(mm['hp'] * 0.7)),
                                  mm['atk'], 22, False)
                e['inst'] = False
            self.bld_cd[nm] = 60.0
            self.say("%s\u3000\u53ec\u6765 2 \u53ea\u8bd5\u70bc\u5080" % nm)
        elif kd == 'sea':
            g = max(1, int(round(8 * getattr(self, 'sea_mul', 1.1))))
            self.sea += g
            self.bld_cd[nm] = 60.0
            self.bld_use()
            self.say("%s\u3000\u8d5b\u5b63\u70b9\u6570 +%d" % (nm, g))
        elif kd == 'melt':
            self.melt_all()
        else:
            if self.hp >= self.maxhp:
                self.say("%s\u3000\u6c14\u8840\u5df2\u6ee1\uff0c\u65e0\u9700\u8c03\u606f" % nm)
                return
            g = max(1, int(self.maxhp * 0.3))
            self.hp = min(self.maxhp, self.hp + g)
            self.pnum(g, False)
            self.bld_cd[nm] = 40.0
            self.say("%s\u3000\u8c03\u606f\uff1a\u6c14\u8840 +%s" % (nm, fmtn(g)))

    def dg_next(self, nm):
        dl = [i for i, m in enumerate(MAPS) if m.get('dg')]
        if self.map_i not in dl:
            self.say("%s\u3000\u53ea\u901a\u5f80\u6d1e\u5929\u6df1\u5c42" % nm)
            return
        k = dl.index(self.map_i) + 1
        if k >= len(dl):
            self.say("%s\u3000\u5df2\u662f\u6d1e\u5929\u6700\u6df1\u5904\uff0c\u65e0\u8def\u53ef\u4e0a" % nm)
            return
        self.goto_map(dl[k])

    def use_one(self, n):
        if self.inv.get(n, 0) <= 0:
            return
        self.eat(n)
        if self.bag_open:
            self.draw_bag()

    def drop_pill(self, n, k=1):
        if self.inv.get(n, 0) <= 0:
            return False
        k = max(1, min(int(k), self.inv[n]))
        self.inv[n] -= k
        if self.inv[n] <= 0:
            self.inv.pop(n, None)
        x = min(WORLD_W - 20, max(20, self.px + random.uniform(-30, 30)))
        y = min(WORLD_H - 20, max(20, self.py + random.uniform(-30, 30)))
        col = PILLS.get(n, (0, 0, '#ffffff'))[2]
        oid = self.cv.create_oval(0, 0, 0, 0, fill=col, outline='#ffffff',
                                  width=1, tags=('game',))
        self.items.append({'x': x, 'y': y, 'kind': 'pill', 'name': n, 'mul': k,
                           'id': oid, 't': time.time(), 'own': 'player'})
        self.say("\u4e22\u5f03\u3010%s\u3011\u00d7%d" % (n, k))
        if self.bag_open:
            self.draw_bag()
        return True

    def use_plain(self):
        for n in ("\u500d\u7387\u4e39", "\u9020\u5316\u4e39", "\u6df7\u5143\u4e39"):
            if self.inv.get(n):
                self.eat(n)
                if self.bag_open:
                    self.draw_bag()
                return
        self.say("\u5305\u91cc\u6ca1\u6709\u53ef\u7528\u670d\u7684\u4e39\u836f")

    def eat_all(self):
        n = 0
        self._silent = True
        try:
            for _guard in range(800):
                if not any(v > 0 for v in self.inv.values()):
                    break
                cap = poison_cap(self.tier)
                ratio = self.poison / cap if cap else 0.0
                use = None
                if ratio > 0.55 and self.inv.get("\u6d17\u9ad3\u4e39"):
                    use = "\u6d17\u9ad3\u4e39"
                if use is None:
                    for k in ("\u6d17\u9ad3\u4e39", "\u6dec\u4f53\u4e39", "\u9020\u5316\u4e39", "\u6df7\u5143\u4e39", "\u7834\u5883\u4e39"):
                        if self.inv.get(k):
                            use = k
                            break
                if use is None:
                    for k, v in self.inv.items():
                        if v > 0:
                            use = k
                            break
                if use is None or not self.eat(use):
                    break
                n += 1
        finally:
            self._silent = False
        if n:
            self.say("\u4e00\u952e\u670d\u4e39\uff1a\u5171\u670d\u4e0b %d \u9897\u3000\u5c5e\u6027\u5df2\u76f4\u63a5\u52a0\u6210" % n)
        else:
            self.say("\u6ca1\u6709\u53ef\u670d\u7684\u4e39\u836f\u3000\u5148\u53bb\u6253\u602a\u6216\u91c7\u6458")

    def lun_act(self, nm):
        if self.lun_n >= LUN_MAX:
            self.say("\u8f6e\u56de\u5df2\u5230\u4e0a\u9650 %d \u6b21\u3000\u4e0d\u53ef\u518d\u8f6e\u56de" % LUN_MAX)
            return
        if self.bld_cd.get(nm, 0.0) > 0:
            self.say("%s\u3000\u8fd8\u9700\u7b49 %.0f \u79d2" % (nm, self.bld_cd[nm]))
            return
        if self.power() < self.lun_pow:
            self.say("\u8f6e\u56de\u9700\u6218\u529b %s\u3000\u5f53\u524d %s\u3000\u8fd8\u5dee %s"
                     % (fmtn(self.lun_pow), fmtn(self.power()),
                        fmtn(max(0, self.lun_pow - self.power()))))
            return
        now = time.time()
        if now - getattr(self, 'lun_ok', 0.0) > 4.0:
            self.lun_ok = now
            self.toast("\u8f6e \u56de \u53f0", "\u518d\u6309\u4e00\u6b21 F \u786e\u8ba4\u8f6e\u56de",
                       "\u9700\u6218\u529b %s\u3000\u5883\u754c\u5f52\u96f6\u3000\u8f6e\u56de\u70b9 +%d\u3000\u7b2c %d/%d \u6b21"
                       % (fmtn(self.lun_pow),
                          max(1, int(round((1 + self.tier // 10)
                                           * getattr(self, 'sea_mul', 1.1)))),
                          self.lun_n + 1, LUN_MAX))
            self.say("\u8f6e\u56de\u4f1a\u91cd\u7f6e\u5883\u754c\u3001\u670d\u4e39\u57fa\u7840\u4e0e\u4e39\u836f\u30004 \u79d2\u5185\u518d\u6309\u4e00\u6b21 F \u786e\u8ba4")
            return
        self.lun_ok = 0.0
        self.lun_pow = int(self.lun_pow) * LUN_STEP
        keep = self.map_i
        pts = 1 + self.tier // 10
        pts = max(1, int(round(pts * getattr(self, 'sea_mul', 1.1))))
        self.lun += pts
        self.lun_n += 1
        apply_lun_scale(self.lun_n)
        self.rank_push()
        self.sea_lun = getattr(self, 'sea_lun', 0) + 1
        self.sea_lun_use = getattr(self, 'sea_lun_use', 0) + 1
        self.tier = 0
        self.exp = 0
        self.poison = 0.0
        self.weak = 0
        self.break_ready = 0
        self.grow = 0.0
        self.quench_n = 0
        self.inv = {}
        self.inv_t = 0.0
        for _it in self.equip:
            if _it:
                _it['dmg'] = 0.0
        self.crit_buff = 0.0
        self.crit_t = 0.0
        self.guard_t = 0.0
        self.guard_t_val = 0.0
        self.combo = 0
        self.combo_t = 0.0
        self.ling_cd = 0.0
        self.pet_sk = 0.0
        self.refresh_stats()
        self.lun_fx()
        self.hp = self.maxhp
        self.bld_cd[nm] = 10.0
        if self.fix_map():
            self.say("\u8f6e\u56de\u540e\u6218\u529b\u4e0d\u8db3\u539f\u56fe\u3000\u5df2\u9000\u56de\uff1a%s" % MAPS[self.map_i]['name'])
            if self.map_i != keep:
                self.enemies = []
                self.items = []
                self.build_world()
        self.save_game()
        self.toast("\u8f6e \u56de \u8f6c \u751f", "\u8f6e\u56de\u70b9 +%d\u3000\u5171 %d \u70b9" % (pts, self.lun),
                   "\u5403\u4e39\u6536\u76ca +%d%%\u3000\u7b2c %d/%d \u6b21\u8f6e\u56de" % (self.lun * 5, self.lun_n, LUN_MAX))
        self.say("\u8f6e\u56de\u5b8c\u6210\uff1a\u5883\u754c\u5f52\u96f6\u3000\u8f6e\u56de\u70b9 +%d\uff08\u7d2f\u8ba1 %d\uff09\u3000\u5403\u4e39\u6536\u76ca +%d%%\u3000\u4e0b\u6b21\u9700\u6218\u529b %s"
                 % (pts, self.lun, self.lun * 5, fmtn(int(self.lun_pow) * LUN_STEP)))

    def lun_fx(self):
        c = self.cv
        c.delete('lunfx')
        cx, cy = W // 2, CY
        self.fx_parts = []
        for _ in range(42):
            a = random.uniform(0, 6.283)
            sp = random.uniform(130, 430)
            r = random.uniform(3, 7)
            it = c.create_oval(cx - r, cy - r, cx + r, cy + r, outline='', tags=('lunfx', 'game'),
                               fill=random.choice(('#fff4d0', '#ffe08a', '#ffc250', '#fffaf0')))
            self.fx_parts.append({'id': it, 'x': cx, 'y': cy, 'vx': math.cos(a) * sp,
                                  'vy': math.sin(a) * sp, 'r': r, 'life': 1.15, 'k': 'dot'})
        for j in range(3):
            it = c.create_oval(cx - 20, cy - 20, cx + 20, cy + 20, outline='#ffe07a',
                               width=3, tags=('lunfx', 'game'))
            self.fx_parts.append({'id': it, 'x': cx, 'y': cy, 'd': 20.0,
                                  'life': 1.2 + j * 0.3, 'k': 'ring'})
        it = c.create_text(cx, cy - 110, text="\u8f6e \u56de \u8f6c \u751f", fill='#fff2c8',
                           font=(F, 52, 'bold'), tags=('lunfx', 'game'))
        self.fx_parts.append({'id': it, 'x': cx, 'y': cy - 110, 'life': 1.7, 'k': 'word'})
        c.tag_raise(it)
        for _e in range(4):
            it = c.create_rectangle(0, 0, 0, 0, fill='#ffe6a0', outline='',
                                    tags=('lunfx', 'game'))
            self.fx_parts.append({'id': it, 'life': 0.5, 'k': 'edge', 'e': _e})
        c.tag_raise('lunfx')

    def fx_step(self, dt):
        c = self.cv
        keep = []
        for p in self.fx_parts:
            p['life'] -= dt
            if p['life'] <= 0:
                c.delete(p['id'])
                continue
            k = p['k']
            if k == 'dot':
                p['x'] += p['vx'] * dt
                p['y'] += p['vy'] * dt
                p['vx'] *= 0.93
                p['vy'] *= 0.93
                r = p['r'] * max(0.2, p['life'])
                c.coords(p['id'], p['x'] - r, p['y'] - r, p['x'] + r, p['y'] + r)
            elif k == 'ring':
                p['d'] += dt * 620
                c.coords(p['id'], p['x'] - p['d'], p['y'] - p['d'],
                         p['x'] + p['d'], p['y'] + p['d'])
            elif k == 'word':
                p['y'] -= dt * 34
                c.coords(p['id'], p['x'], p['y'])
            elif k == 'edge':
                th = max(2.0, 30.0 * p['life'] / 0.5)
                if p['e'] == 0:
                    c.coords(p['id'], 0, 0, W, th)
                elif p['e'] == 1:
                    c.coords(p['id'], 0, H - th, W, H)
                elif p['e'] == 2:
                    c.coords(p['id'], 0, 0, th, H)
                else:
                    c.coords(p['id'], W - th, 0, W, H)
            keep.append(p)
        self.fx_parts = keep

    def bld_act(self, nm=None):
        nm = nm or self.near_bld()
        if not nm:
            self.say("\u9644\u8fd1\u6ca1\u6709\u53ef\u4e92\u52a8\u7684\u5efa\u7b51\u3000\u8d70\u8fd1\u5efa\u7b51\u518d\u6309 F")
            return
        if self.bld_cd.get(nm, 0.0) > 0:
            self.say("%s\u3000\u8fd8\u9700\u7b49 %.0f \u79d2" % (nm, self.bld_cd[nm]))
            return
        if "\u8f6e\u56de\u53f0" in nm or "\u8f6e\u53f0" in nm:
            self.lun_act(nm)
            return
        if "\u5c42\u95e8" in nm:
            self.dg_next(nm)
            return
        kd = SIG_KIND.get(nm)
        if kd:
            self.sig_act(nm, kd)
            return
        if "\u6302\u673a\u6c60" in nm:
            self.toggle_idle()
        elif "\u500d\u7387\u9f9b" in nm:
            self.newbie_mul(nm)
        elif "\u4e39\u623f" in nm:
            self.melt_all()
        elif "\u4f20\u9001\u9635" in nm:
            if not self.show_info:
                self.toggle_info()
        elif "\u70bc\u5668\u574a" in nm or "\u7089" in nm:
            if MAPS[self.map_i].get('func'):
                self.toggle_synth()
            elif not self.eq_open:
                self.toggle_eq()
        elif "\u796d\u575b" in nm:
            if not self.show_season:
                self.toggle_season()
        elif "\u5b9d\u9601" in nm:
            if self.sea >= 100:
                self.sea -= 100
                self.inv["\u7834\u5883\u4e39"] = self.inv.get("\u7834\u5883\u4e39", 0) + 1
                self.bld_cd[nm] = 20.0
                self.toast("\u5b9d \u9601 \u5151 \u6362", "\u7834\u5883\u4e39 \u00d71", "\u8017\u8d5b\u5b63\u70b9\u6570 100")
                self.say("\u5b9d\u9601\u5151\u6362\uff1a\u7834\u5883\u4e39\u00d71\u3000\u8d5b\u5b63\u70b9\u6570 -100")
            else:
                self.say("\u5b9d\u9601\u9700 100 \u8d5b\u5b63\u70b9\u6570\u3000\u5f53\u524d %d" % self.sea)
        elif "\u901a\u5929\u5854" in nm or "\u767b\u5854\u53f0" in nm:
            self.cmd_tw()
        elif "\u836f\u5703" in nm:
            pill = roll_pill(self.mtier())
            self.inv[pill] = self.inv.get(pill, 0) + 1
            self.bld_cd[nm] = 45.0
            self.say("\u836f\u5703\u91c7\u6458\uff1a\u5f97\u3010%s\u3011\u00d71" % pill)
        elif "\u708e\u6c60" in nm:
            if self.yuan < 30:
                self.say("\u708e\u6c60\u6dec\u4f53\u9700 30 \u4e39\u5143\u3000\u5f53\u524d %s" % fmtn(self.yuan))
                return
            self.yuan -= 30
            self.grow += 0.001
            self.refresh_stats()
            self.bld_cd[nm] = 20.0
            self.say("\u708e\u6c60\u6dec\u4f53\uff1a\u57fa\u7840\u5c5e\u6027 +0.1%%\u3000\u7d2f\u8ba1 +%.2f%%" % (self.grow * 100))
        elif "\u8bd5\u70bc\u53f0" in nm:
            if self.inst:
                self.say("\u8bd5\u70bc\u53f0\uff1a\u6b63\u5728\u526f\u672c\u4e2d\uff0c\u5148\u51fa\u526f\u672c")
                return
            mm = MAPS[self.map_i]
            for _ in range(3):
                e = self.spawn_at(self.px + random.uniform(-100, 100),
                                  self.py + random.uniform(-100, 100), "\u8bd5\u70bc\u5080", '#c88a5a',
                                  max(20, int(mm['hp'] * 0.8)), mm['atk'], 22, False)
                e['inst'] = False
            self.bld_cd[nm] = 30.0
            self.bld_use()
            self.say("\u8bd5\u70bc\u53f0\uff1a\u53ec\u6765 3 \u53ea\u8bd5\u70bc\u5080")
        elif "\u9274\u5b9a\u53f0" in nm:
            if not self.show_appr:
                self.toggle_appraise()
            self.bld_use()
        elif "\u60ac\u8d4f\u680f" in nm:
            if not self.show_task:
                self.toggle_task()
            self.bld_use()
        elif "\u4ed3\u5e93" in nm:
            self.toggle_bag()
            self.bld_use()
        elif "\u7075\u5ba0\u680f" in nm:
            if not self.show_pet:
                self.toggle_pet()
            self.bld_use()
        elif "\u529f\u6cd5\u7891" in nm:
            if self.yuan < 30:
                self.say("\u53c2\u609f\u529f\u6cd5\u9700 30 \u4e39\u5143\u3000\u5f53\u524d %s" % fmtn(self.yuan))
                return
            self.yuan -= 30
            self.grow += 0.001
            self.refresh_stats()
            self.bld_cd[nm] = 60.0
            self.bld_use()
            self.say("\u529f\u6cd5\u7891\u53c2\u609f\uff1a\u57fa\u7840\u5c5e\u6027 +0.1%%\u3000\u7d2f\u8ba1 +%.2f%%" % (self.grow * 100))
        elif "\u5ba2\u6808" in nm:
            if self.hp >= self.maxhp:
                self.say("\u5ba2\u6808\uff1a\u6c14\u8840\u5df2\u6ee1\uff0c\u4e0d\u5fc5\u6b47\u811a")
                return
            gain = max(1, int(self.maxhp * 0.6))
            self.hp = min(self.maxhp, self.hp + gain)
            self.pnum(gain, False)
            self.bld_cd[nm] = 30.0
            self.bld_use()
            self.save_game()
            self.say("\u5ba2\u6808\u6b47\u811a\uff1a\u6c14\u8840 +%s\u3000\u5df2\u81ea\u52a8\u5b58\u76d8" % fmtn(gain))
        elif "\u5546\u4f1a" in nm:
            if self.yuan < 60:
                self.say("\u5546\u4f1a\u4ea4\u6613\u9700 60 \u4e39\u5143\u3000\u5f53\u524d %s" % fmtn(self.yuan))
                return
            self.yuan -= 60
            pill = roll_pill(self.mtier())
            n = max(1, int(round(getattr(self, 'sea_mul', 1.1))))
            self.inv[pill] = self.inv.get(pill, 0) + n
            self.bld_cd[nm] = 30.0
            self.bld_use()
            self.say("\u5546\u4f1a\u4ea4\u6613\uff1a\u5f97\u3010%s\u3011\u00d7%d" % (pill, n))
        elif "\u5360\u661f\u53f0" in nm:
            g = max(1, int(round(12 * getattr(self, 'sea_mul', 1.1))))
            self.sea += g
            self.yuan += g
            self.bld_cd[nm] = 30.0
            self.bld_use()
            self.say("\u5360\u661f\u53f0\u5360\u535c\uff1a\u8d5b\u5b63\u70b9\u6570 +%d\u3000\u4e39\u5143 +%d" % (g, g))
        elif "\u64c2\u53f0" in nm:
            if self.inst:
                self.say("\u64c2\u53f0\uff1a\u6b63\u5728\u526f\u672c\u4e2d\uff0c\u5148\u51fa\u526f\u672c")
                return
            mm = MAPS[self.map_i]
            e = self.spawn_at(self.px, self.py - 120, "\u64c2\u4e3b", '#e8c060',
                              max(300, int(mm['hp'] * 8)), max(8, int(mm['atk'] * 2)), 26, True)
            e['inst'] = False
            e['boss'] = True
            self.yuan += 20
            self.bld_cd[nm] = 40.0
            self.bld_use()
            self.say("\u64c2\u53f0\uff1a\u64c2\u4e3b\u767b\u573a\u3000\u4e39\u5143 +20")
        else:
            if self.hp >= self.maxhp:
                self.say("%s\uff1a\u6c14\u8840\u5df2\u6ee1\uff0c\u65e0\u9700\u6253\u5750" % nm)
                return
            gain = max(1, int(self.maxhp * 0.35))
            self.hp = min(self.maxhp, self.hp + gain)
            self.pnum(gain, False)
            self.bld_cd[nm] = 25.0
            self.say("%s \u6253\u5750\uff1a\u6c14\u8840 +%s" % (nm, fmtn(gain)))

    def pnum(self, v, hurt=False):
        if getattr(self, '_silent', False):
            return
        v = int(v)
        if v <= 0:
            return
        col = '#ff5c4a' if hurt else '#5ef08a'
        fs = 21 if hurt else 17
        tid = self.cv.create_text(0, 0, text=('-' if hurt else '+') + fmtn(v), fill=col,
                                  font=(F, fs, 'bold'), tags=('game',))
        sid = self.cv.create_text(0, 0, text=('-' if hurt else '+') + fmtn(v), fill='#0a0806',
                                  font=(F, fs, 'bold'), tags=('game',))
        self.cv.tag_lower(sid, tid)
        stk = len([t for t in self.texts if t.get('pn')])
        if stk > 4:
            stk = 4
        side = -1 if (self.frame // 3) % 2 else 1
        self.texts.append({'x': self.px, 'y': self.py, 'id': tid, 'sid': sid,
                           't': 0.95 if hurt else 0.85, 'follow': True, 'pn': True,
                           'oy': -40 - stk * 19,
                           'ox': side * (26 + stk * 12) - 26,
                           'drift': side * random.uniform(6, 20)})

    def tval(self, key):
        return {'kills': self.kills, 'drops': self.drops, 'eaten': self.eaten,
                'tier': self.tier, 'tw': self.tw_best, 'dg': self.dg_clear,
                'ident': self.ident_n, 'boss': len(self.boss_kill),
                'pillget': getattr(self, 'pill_get', 0),
                'quench': getattr(self, 'quench_n', 0),
                'lot': getattr(self, 'lot_n', 0)}.get(key, 0)

    def rw_txt(self, rw):
        return ("\u4e39\u5143 +%s" % fmtn(rw[1])) if rw[0] == 'yuan' else "%s\u00d7%d" % (rw[1], rw[2])

    def grant(self, rw):
        if rw[0] == 'yuan':
            self.yuan += rw[1]
            return "\u4e39\u5143 +%s" % fmtn(rw[1])
        self.inv[rw[1]] = self.inv.get(rw[1], 0) + rw[2]
        return "%s \u00d7%d" % (rw[1], rw[2])

    def toast(self, title, name, sub=''):
        if getattr(self, '_silent', False):
            return
        self.toasts.append({'title': title, 'name': name, 'sub': sub,
                            't': 0.0, 'life': 3.4, 'items': None})

    def clear_toasts(self):
        self.cv.delete('ts')
        self.toasts = []

    def tick_toasts(self, dt):
        for t in self.toasts[:]:
            t['t'] += dt
            if t['t'] >= t['life']:
                for oid in (t['items'] or {}).values():
                    self.cv.delete(oid)
                self.toasts.remove(t)

    def draw_toast(self):
        c = self.cv
        tw = 302
        for i, t in enumerate(self.toasts[:3]):
            pin = min(1.0, t['t'] / 0.20)
            pout = min(1.0, (t['life'] - t['t']) / 0.28)
            p = max(0.0, min(pin, pout))
            x1 = W - 14 + (1 - p) * (tw + 24)
            x0 = x1 - tw
            y0 = 104 + i * 64
            y1 = y0 + 56
            its = t['items']
            if not its:
                its = {}
                its['sh'] = c.create_rectangle(0, 0, 0, 0, fill='#05070a', outline='',
                                               tags=('ts',))
                its['bg'] = c.create_rectangle(0, 0, 0, 0, fill='#1b1720',
                                               outline='#d8b84a', width=2, tags=('ts',))
                its['ic'] = c.create_rectangle(0, 0, 0, 0, fill='#3a2f16',
                                               outline='#e8d08a', tags=('ts',))
                its['dm'] = c.create_polygon(0, 0, 0, 0, 0, 0, 0, 0, fill='#f5cd5f',
                                             outline='', tags=('ts',))
                its['t1'] = c.create_text(0, 0, text=t['title'], fill='#d8b84a',
                                          anchor='w', font=(F, 9, 'bold'), tags=('ts',))
                its['t2'] = c.create_text(0, 0, text=t['name'], fill='#f4efe0',
                                          anchor='w', font=(F, 12, 'bold'), tags=('ts',))
                its['t3'] = c.create_text(0, 0, text=t['sub'], fill='#8ad0a0',
                                          anchor='w', font=(F, 9), tags=('ts',))
                t['items'] = its
            c.coords(its['sh'], x0 + 6, y0 + 6, x1 + 6, y1 + 6)
            c.coords(its['bg'], x0, y0, x1, y1)
            c.coords(its['ic'], x0 + 9, y0 + 12, x0 + 43, y1 - 12)
            cx, cy = x0 + 26, (y0 + y1) / 2
            c.coords(its['dm'], cx, cy - 9, cx + 9, cy, cx, cy + 9, cx - 9, cy)
            c.coords(its['t1'], x0 + 52, y0 + 15)
            c.coords(its['t2'], x0 + 52, y0 + 32)
            c.coords(its['t3'], x0 + 52, y0 + 45)
        if self.toasts:
            c.tag_raise('ts')

    def day_roll(self):
        today = datetime.date.today().isoformat()
        if self.ddate == today:
            return
        self.ddate = today
        self.ddone = []
        self.bdn = []
        self.dct = {'kills': self.kills, 'drops': self.drops,
                    'eaten': self.eaten, 'ident': self.ident_n}

    def dval(self, key):
        return max(0, self.tval(key) - self.dct.get(key, 0))

    def ach_check(self):
        awarded = False
        for nm, key, need, rw in ACH:
            if nm in self.achd or self.tval(key) < need:
                continue
            self.achd.append(nm)
            self.ach_n = getattr(self, 'ach_n', 0) + 1
            sub = self.grant(rw)
            awarded = True
            self.toast("\u6210 \u5c31 \u8fbe \u6210", nm, sub)
            self.say("\u6210\u5c31\u8fbe\u6210\u3010%s\u3011%s" % (nm, sub))
        if awarded:
            self.save_game()

    def daily_check(self):
        awarded = False
        for nm, key, need, rw in DAILY:
            if nm in self.ddone or self.dval(key) < need:
                continue
            self.ddone.append(nm)
            sub = self.grant(rw)
            awarded = True
            self.toast("\u6bcf \u65e5 \u5b8c \u6210", nm, sub)
            self.say("\u6bcf\u65e5\u4efb\u52a1\u3010%s\u3011%s" % (nm, sub))
        if awarded:
            self.save_game()

    def check_tasks(self):
        awarded = False
        for tid, nm, key, need, rw in TASKS:
            if tid in self.tqd or self.tval(key) < need:
                continue
            self.tqd.append(tid)
            sub = self.grant(rw)
            awarded = True
            self.toast("\u4efb \u52a1 \u8fbe \u6210", nm, sub)
            self.say("\u4efb\u52a1\u8fbe\u6210\u3010%s\u3011%s" % (nm, sub))
        if awarded:
            self.save_game()

    def toggle_task(self):
        self.show_task = not self.show_task
        self.draw_task()

    def play_txt(self):
        s = int(self.play_t)
        if s >= 3600:
            return "%d\u65f6%d\u5206" % (s // 3600, (s % 3600) // 60)
        return "%d\u5206%d\u79d2" % (s // 60, s % 60)

    def draw_task(self):
        c = self.cv
        c.delete('taskp')
        if not self.show_task:
            return
        x0, y0, w0, h0 = 108, 118, 984, 520
        c.create_rectangle(x0 - 8, y0 - 38, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('taskp',))
        c.create_text(x0, y0 - 20, text="\u4efb \u52a1 \u00b7 \u6210 \u5c31 \u00b7 \u6bcf \u65e5", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('taskp',))
        c.create_text(x0 + w0, y0 - 20, text="J \u5173\u95ed\u3000\u8fbe\u6807\u81ea\u52a8\u53d1\u5956", fill=DIM,
                      anchor='e', font=(F, 10), tags=('taskp',))
        # task rows
        c.create_text(x0 + 4, y0 + 4, text="\u4e3b\u7ebf\u4efb\u52a1", fill='#d0a878', anchor='w',
                      font=(F, 10, 'bold'), tags=('taskp',))
        for i, (tid, nm, key, need, rw) in enumerate(TASKS):
            yy = y0 + 26 + i * 21
            done = tid in self.tqd
            cur = min(need, self.tval(key))
            c.create_text(x0 + 4, yy, text=("\u221a " if done else "\u00b7 ") + nm,
                          fill=('#7fc98e' if done else INK), anchor='w', font=(F, 9),
                          tags=('taskp',))
            c.create_rectangle(x0 + 206, yy - 5, x0 + 276, yy + 5, fill='#191512',
                               outline='#3a2e1a', tags=('taskp',))
            c.create_rectangle(x0 + 206, yy - 5,
                               x0 + 206 + 70 * cur / max(1, need), yy + 5,
                               fill=('#3a6a46' if done else '#6a5230'), outline='',
                               tags=('taskp',))
            c.create_text(x0 + 282, yy, text='%s/%s' % (fmtn(cur), fmtn(need)),
                          fill='#b9b2a2', anchor='w', font=(F, 8), tags=('taskp',))
            c.create_text(x0 + 350, yy, text=self.rw_txt(rw), fill='#c8b478', anchor='w',
                          font=(F, 8), tags=('taskp',))
        # ach rows
        ax = x0 + 430
        c.create_text(ax, y0 + 4, text="\u6c38\u4e45\u6210\u5c31 %d/%d" % (len(self.achd), len(ACH)),
                      fill='#d0a878', anchor='w', font=(F, 10, 'bold'), tags=('taskp',))
        for i, (nm, key, need, rw) in enumerate(ACH):
            yy = y0 + 26 + i * 21
            done = nm in self.achd
            cur = min(need, self.tval(key))
            c.create_text(ax, yy, text=("\u2605 " if done else "\u00b7 ") + nm,
                          fill=('#f0d060' if done else INK), anchor='w', font=(F, 9),
                          tags=('taskp',))
            c.create_rectangle(ax + 150, yy - 5, ax + 214, yy + 5, fill='#191512',
                               outline='#3a2e1a', tags=('taskp',))
            c.create_rectangle(ax + 150, yy - 5, ax + 150 + 64 * cur / max(1, need), yy + 5,
                               fill=('#8a6a20' if done else '#5a4a24'), outline='',
                               tags=('taskp',))
            c.create_text(ax + 220, yy, text='%s/%s' % (fmtn(cur), fmtn(need)),
                          fill='#b9b2a2', anchor='w', font=(F, 8), tags=('taskp',))
        # daily rows
        dx = x0 + 700
        c.create_text(dx, y0 + 4, text="\u6bcf\u65e5\u4efb\u52a1 %d/%d" % (len(self.ddone), len(DAILY)),
                      fill='#d0a878', anchor='w', font=(F, 10, 'bold'), tags=('taskp',))
        for i, (nm, key, need, rw) in enumerate(DAILY):
            yy = y0 + 26 + i * 21
            done = nm in self.ddone
            cur = min(need, self.dval(key))
            c.create_text(dx, yy, text=("\u221a " if done else "\u00b7 ") + nm,
                          fill=('#7fc98e' if done else INK), anchor='w', font=(F, 9),
                          tags=('taskp',))
            c.create_text(dx + 136, yy, text='%s/%s' % (fmtn(cur), fmtn(need)),
                          fill='#b9b2a2', anchor='w', font=(F, 8), tags=('taskp',))
            c.create_text(dx + 200, yy, text=self.rw_txt(rw), fill='#c8b478', anchor='w',
                          font=(F, 8), tags=('taskp',))
        # stats
        sy = y0 + 300
        c.create_line(x0, sy - 12, x0 + w0, sy - 12, fill='#3a2e1a', tags=('taskp',))
        c.create_text(x0 + 4, sy, text="\u6218 \u7ee9", fill=GOLD, anchor='w', font=(F, 11, 'bold'),
                      tags=('taskp',))
        rows = [("\u9053\u53f7", self.pname), ("\u5883\u754c", REALM[min(self.tier, len(REALM) - 1)]),
                ("\u6bb5\u4f4d", RANK[min(self.tier, len(RANK) - 1)]),
                ("\u6218\u529b", fmtn(self.power())), ("\u603b\u51fb\u6740", fmtn(self.kills)),
                ("\u7206\u4e39", fmtn(self.drops)), ("\u670d\u4e39", fmtn(self.eaten)),
                ("\u9274\u5b9a", fmtn(self.ident_n)),
                ("\u5b9d\u5149\u5347\u9636", fmtn(getattr(self, 'shine_n', 0))),
                ("\u7075\u5ba0\u517b\u6210", fmtn(getattr(self, 'pet_up_n', 0))),
                ("BOSS \u9996\u6740", "%d / %d \u56fe" % (len(self.boss_kill), len(MAPS))),
                ("\u6700\u9ad8\u5854\u5c42", "\u7b2c %d \u5c42 \u00b7 \u767b\u5854 %d \u6b21" % (self.tw_best, getattr(self, 'tw_clear_n', 0))),
                ("\u5854\u5185\u8fdb\u5ea6", "\u7b2c %d \u5c42" % self.tw_floor),
                ("\u79d8\u5883\u901a\u5173", "%d \u6b21" % self.dg_clear), ("\u5b58\u7eed\u65f6\u957f", self.play_txt()),
                ("\u8d5b\u5b63\u70b9\u6570", fmtn(self.sea)),
                ("PVP \u51fb\u6740", str(self.pvp_kill)),
                ("PVP \u8fde\u80dc/\u6700\u9ad8", str(getattr(self, 'pvp_streak', 0)) + " / " + str(getattr(self, 'pvp_best', 0))),
                ("PVP \u9635\u4ea1", str(self.pvp_dead)),
                ("PVP \u80dc\u7387", "0%" if self.pvp_kill + self.pvp_dead == 0 else "%d%%" % int(round(100.0 * self.pvp_kill / (self.pvp_kill + self.pvp_dead))))]
        for i, (k, v) in enumerate(rows):
            cx = x0 + 4 + (i % 4) * 240
            cy = sy + 26 + (i // 4) * 22
            c.create_text(cx, cy, text=k, fill=DIM, anchor='w', font=(F, 9), tags=('taskp',))
            c.create_text(cx + 70, cy, text=v, fill=INK, anchor='w', font=(F, 10, 'bold'),
                          tags=('taskp',))
        c.create_text(x0, y0 + h0 - 16, text="\u4e3b\u7ebf %d/%d\u3000\u6210\u5c31 %d/%d\u3000\u6bcf\u65e5 %d/%d"
                      "\u3000\u5956\u52b1\u81ea\u52a8\u5165\u5305" % (len(self.tqd), len(TASKS), len(self.achd),
                                          len(ACH), len(self.ddone), len(DAILY)),
                      fill='#6e6a72', anchor='w', font=(F, 9), tags=('taskp',))
        c.tag_raise('taskp')

    def toggle_appraise(self):
        self.show_appr = not self.show_appr
        self.draw_appraise()

    def draw_appraise(self):
        c = self.cv
        c.delete('appr')
        if not self.show_appr:
            return
        x0, y0, w0, h0 = 128, 120, 942, 460
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0d0b08',
                           outline='#8a6b34', width=2, tags=('appr',))
        c.create_text(x0, y0 - 18, text="\u9274 \u5b9a \u53f0", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('appr',))
        c.create_text(x0 + w0, y0 - 18, text="Y \u5173\u95ed\u3000\u70b9\u88c5\u5907\u6216\u8bcd\u6761\u770b\u8be6\u60c5", fill=DIM,
                      anchor='e', font=(F, 10), tags=('appr',))
        c.create_text(x0 + 4, y0, text="\u5df2 \u7a7f \u6234", fill='#d0a878', anchor='w',
                      font=(F, 10, 'bold'), tags=('appr',))
        ey = y0 + 22
        worn = 0
        for s_i, it in enumerate(self.equip):
            if not it:
                continue
            worn += 1
            yy = ey + (worn - 1) * 24
            col = QUAL[it['q']][1]
            rid = 'aeq%d' % s_i
            c.create_rectangle(x0 - 2, yy - 11, x0 + 500, yy + 11, fill='#14100c',
                               outline='', tags=('appr', rid))
            c.create_text(x0 + 4, yy, text="%s\u00b7Lv%d" % (QUAL[it['q']][0], it['lv']),
                          fill=col, anchor='w', font=(F, 9, 'bold'), tags=('appr', rid))
            c.create_text(x0 + 92, yy, text=EQUIP_N[it['slot']], fill=INK, anchor='w',
                          font=(F, 9), tags=('appr', rid))
            af = "\u00b7".join(it.get('af') or []) or "\u65e0\u8bcd\u6761"
            c.create_text(x0 + 150, yy, text=af[:22], fill='#9ad0a0', anchor='w',
                          font=(F, 8), tags=('appr', rid))
            c.create_text(x0 + 420, yy, text="\u653b%d \u9632%d \u8840%s" % (it['atk'], it['df'], fmtn(it['hp'])),
                          fill='#b8b2a2', anchor='w', font=(F, 8), tags=('appr', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, k=s_i: self.appr_pick('eq', k))
        if not worn:
            c.create_text(x0 + 4, ey + 2, text="\u5c1a\u672a\u7a7f\u6234\u88c5\u5907", fill='#6a6458', anchor='w',
                          font=(F, 10), tags=('appr',))
        by = ey + 6 * 24 + 14
        c.create_line(x0, by - 8, x0 + w0, by - 8, fill='#3a2e1a', tags=('appr',))
        _unid = sum(1 for _it in self.bag if not _it.get('app', False))
        c.create_text(x0 + 4, by + 4, text="\u80cc \u5305\uff08\u5168\u90e8\u80cc\u5305\uff09\u3000\u672a\u9274 %d" % _unid, fill='#d0a878', anchor='w',
                      font=(F, 10, 'bold'), tags=('appr',))
        if not self.bag:
            c.create_text(x0 + 180, by + 4, text="\u80cc\u5305\u7a7a\u7a7a\uff0c\u5148\u53bb\u6253\u5b9d", fill='#6a6458',
                          anchor='w', font=(F, 10), tags=('appr',))
        _avis = 10
        _aoff = max(0, min(max(0, len(self.bag) - _avis), getattr(self, 'appr_off', 0)))
        self.appr_off = _aoff
        for _avi in range(_avis):
            i = _aoff + _avi
            if i >= len(self.bag):
                continue
            it = self.bag[i]
            yy = by + 18 + _avi * 18
            done = it.get('app', False)
            col = QUAL[it['q']][1]
            rid = 'abg%d' % i
            c.create_rectangle(x0 - 2, yy - 11, x0 + 500, yy + 11, fill='#14100c',
                               outline='', tags=('appr', rid))
            c.create_text(x0 + 4, yy, text="%s\u00b7Lv%d" % (QUAL[it['q']][0], it['lv']),
                          fill=col, anchor='w', font=(F, 9, 'bold'), tags=('appr', rid))
            c.create_text(x0 + 92, yy, text=EQUIP_N[it['slot']], fill=INK, anchor='w',
                          font=(F, 9), tags=('appr', rid))
            af = "\u00b7".join(it.get('af') or []) or ("\uff08\u672a\u9274\u5b9a\uff09" if not done else "\u65e0\u8bcd\u6761")
            c.create_text(x0 + 150, yy, text=af[:22], fill=('#9ad0a0' if done else '#8a8070'),
                          anchor='w', font=(F, 8), tags=('appr', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, k=i: self.appr_pick('bg', k))
            if done:
                c.create_text(x0 + 430, yy, text="\u5df2\u9274\u5b9a", fill='#6a6458', anchor='w',
                              font=(F, 9), tags=('appr',))
                continue
            c.create_text(x0 + 430, yy, text="%d \u4e39\u5143" % self.app_cost(it), fill='#c8b478',
                          anchor='w', font=(F, 9), tags=('appr',))
            rid2 = 'abt%d' % i
            c.create_rectangle(x0 + 500, yy - 10, x0 + 566, yy + 10, fill='#2e2412',
                               outline='#a8863c', tags=('appr', rid2))
            c.create_text(x0 + 533, yy, text="\u9274 \u5b9a", fill='#f0d890', font=(F, 9, 'bold'),
                          tags=('appr', rid2))
            c.tag_bind(rid2, '<Button-1>', lambda e, k=i: self.identify(k))
        sel = getattr(self, 'appr_sel', None)
        sx = x0 + 590
        c.create_rectangle(sx - 8, y0 - 4, x0 + w0, y0 + 330, fill='#0a0906',
                           outline='#5a4824', tags=('appr',))
        c.create_text(sx + 4, y0 + 312, text="I-V " + "\u8bcd\u6761\u9636\u6570\uff0c\u9636\u6570\u8d8a\u9ad8\u52a0\u6210\u8d8a\u597d",
                      fill=DIM, anchor='w', font=(F, 8), tags=('appr',))
        c.create_rectangle(sx - 2, y0 + 282, x0 + w0 - 10, y0 + 306, fill='#2e2412',
                           outline='#a8863c', tags=('appr', 'apprall'))
        c.create_text((sx + x0 + w0 - 10) / 2, y0 + 294, text="\u4e00\u952e\u9274\u5b9a",
                      fill='#f0d890', anchor='center', font=(F, 10, 'bold'), tags=('appr', 'apprall'))
        c.tag_bind('apprall', '<Button-1>', lambda e: self.appraise_all())
        if sel:
            kind, si = sel
            it = None
            if kind == 'eq' and si < len(self.equip):
                it = self.equip[si]
            if kind == 'bg' and si < len(self.bag):
                it = self.bag[si]
            if it is not None:
                col = QUAL[it['q']][1]
                c.create_text(sx + 4, y0 + 12, text="%s\u00b7%s Lv%d" % (QUAL[it['q']][0],
                              EQUIP_N[it['slot']], it['lv']), fill=col, anchor='w',
                              font=(F, 11, 'bold'), tags=('appr',))
                c.create_text(sx + 4, y0 + 36, text="\u653b %d\u3000\u9632 %d\u3000\u8840 %s" % (it['atk'], it['df'],
                              fmtn(it['hp'])), fill='#e0d8c4', anchor='w', font=(F, 9),
                              tags=('appr',))
                c.create_text(sx + 4, y0 + 56, text="\u66b4 %.1f%%\u3000\u5438 %.1f%%\u3000\u4f24 %.1f%%"
                              % (it['crit'] * 100, it['drain'] * 100, it['dmg'] * 100),
                              fill='#c8c2b2', anchor='w', font=(F, 9), tags=('appr',))
                _done = bool(it.get('app', False))
                if _done:
                    _base, _rank, _total = self.score_parts(it)
                    c.create_text(sx + 280, y0 + 12, text="\u8bc4\u5206 %s\u00b7\u57fa\u7840%s \u9636%s\u3000%s" % (fmtn(_total), fmtn(_base), fmtn(_rank), self.eq_comment(it)), fill='#d0a878', anchor='e', font=(F, 10, 'bold'), tags=('appr',))
                else:
                    c.create_text(sx + 280, y0 + 12, text="\u672a\u9274\u5b9a\u3000\u8bc4\u5206\u8bc4\u8bed\u5f85\u9274\u5b9a", fill=DIM, anchor='e', font=(F, 10, 'bold'), tags=('appr',))
                c.create_text(sx + 4, y0 + 80, text="\u8bcd\u6761\uff08\u70b9\u51fb\u770b\u6548\u679c\uff09", fill='#d0a878',
                              anchor='w', font=(F, 9, 'bold'), tags=('appr',))
                af = it.get('af') or [] if _done else []
                if not _done:
                    c.create_text(sx + 4, y0 + 102, text="\u672a\u9274\u5b9a\u88c5\u5907\uff0c\u8bcd\u6761\u4e0e\u8bc4\u5206\u5f85\u9274\u5b9a\u540e\u63ed\u6653", fill='#6a6458',
                                  anchor='w', font=(F, 9), tags=('appr',))
                elif not af:
                    c.create_text(sx + 4, y0 + 102, text="\u65e0\u8bcd\u6761", fill='#6a6458',
                                  anchor='w', font=(F, 9), tags=('appr',))
                else:
                    for k2, an in enumerate(af[:6]):
                        yy = y0 + 102 + k2 * 34
                        kd = AFFIX_NAME.get(an, 'atk')
                        ag = it.get('afg') or []
                        av = it.get('afv') or []
                        gr = ag[k2] if k2 < len(ag) else 1
                        tv = av[k2] if k2 < len(av) else ''
                        rid = 'aaf%d' % k2
                        c.create_rectangle(sx - 2, yy - 12, x0 + w0 - 6, yy + 18, fill='#15110c',
                                           outline='', tags=('appr', rid))
                        c.create_text(sx + 4, yy, text="%s %s +%s" % (ROMAN[gr - 1], an, tv),
                                      fill='#9ad0a0', anchor='w', font=(F, 9, 'bold'), tags=('appr', rid))
                        c.create_text(sx + 150, yy, text="%s\u7c7b" % AFFIX_KD.get(kd, "\u653b\u51fb"),
                                      fill='#c8b478', anchor='w', font=(F, 8), tags=('appr', rid))
                        c.create_text(sx + 4, yy + 13, text=AFFIX_DESC.get(kd, "")[:34],
                                      fill='#8f8a7e', anchor='w', font=(F, 8), tags=('appr', rid))
                        c.tag_bind(rid, '<Button-1>', lambda e, a=an: self.appr_affix(a))
            else:
                c.create_text(sx + 4, y0 + 12, text="\u88c5\u5907\u5df2\u4e0d\u5728", fill=DIM, anchor='w',
                              font=(F, 9), tags=('appr',))
        else:
            c.create_text(sx + 4, y0 + 12, text="\u70b9\u5de6\u4fa7\u88c5\u5907\u67e5\u770b\u8be6\u60c5", fill='#6a6458',
                          anchor='w', font=(F, 10), tags=('appr',))
            c.create_text(sx + 4, y0 + 36, text="\u8bcd\u6761\u5206\u653b\u51fb\u3001\u9632\u5fa1\u3001\u6c14\u8840\u3001\u66b4\u51fb\u3001\u5438\u8840\u3001\u4f24\u5bb3\u516d\u7c7b",
                          fill='#6e6a62', anchor='w', font=(F, 8), tags=('appr',))
        c.create_text(x0 + 4, y0 + 350, text="\u8bcd\u6761\u4e0e\u88c5\u5907\u8bcd\u6761\u540c\u540d\u4e0d\u91cd\u590d\uff1b\u5f3a\u5316\u7b49\u7ea7\u968f\u88c5\u5907\u7b49\u7ea7\u653e\u5927\u57fa\u7840\u5c5e\u6027\u3002", fill='#6e6a62', anchor='w', font=(F, 9), tags=('appr',))
        c.create_text(x0 + 4, y0 + 440, text="\u9274\u5b9a\u6309\u54c1\u8d28\u6d17\u51fa\u8bcd\u6761\uff0c\u8bcd\u6761\u503c\u968f\u56fe\u7ea7\u4e0e\u54c1\u8d28\u63d0\u5347",
                      fill='#6e6a62', anchor='w', font=(F, 9), tags=('appr',))
        summary = getattr(self, 'appr_summary', None)
        ri = getattr(self, 'appr_result', None)
        if summary is not None:
            mleft = x0 + 220
            mright = x0 + w0 - 220
            mcx = x0 + w0 / 2
            best = summary.get('best')
            c.create_rectangle(mleft, y0 + 150, mright, y0 + 390, fill='#14100c',
                               outline='#a8863c', width=2, tags=('appr', 'apprres'))
            c.create_text(mcx, y0 + 174, text="\u4e00\u952e\u9274\u5b9a\u603b\u7ed3", fill=GOLD, anchor='center',
                          font=(F, 13, 'bold'), tags=('appr', 'apprres'))
            c.create_text(mcx, y0 + 202, text="\u9274\u5b9a %d \u4ef6\u3000\u8017 %s \u4e39\u5143"
                          % (summary['n'], fmtn(summary['cost'])), fill='#e0d8c4', anchor='center',
                          font=(F, 10, 'bold'), tags=('appr', 'apprres'))
            if best is not None:
                best_txt = "\u6700\u4f73\uff1a%s\u00b7%s Lv%d\u3000\u8bc4\u5206 %s\u3000%s" % (
                    QUAL[best['q']][0], EQUIP_N[best['slot']], best['lv'],
                    fmtn(self.score(best)), self.eq_comment(best))
            else:
                best_txt = ''
            c.create_text(mcx, y0 + 228, text=best_txt, fill='#e0d8c4', anchor='center',
                          font=(F, 9), tags=('appr', 'apprres'))
            order = ['\u4eba\u4e0a\u4eba', '\u592f\u4e2d\u592f', '\u5b9d\u4e2d\u5b9d', '\u5e73\u4e2d\u5e73', '\u51e1\u4e2d\u51e1']
            parts = ["%s\u00d7%d" % (lab, summary['comments'][lab]) for lab in order if lab in summary['comments']]
            c.create_text(mcx, y0 + 256, text="\u8bc4\u8bed\u5206\u5e03\uff1a" + '\u3000'.join(parts),
                          fill='#9ad0a0', anchor='center', font=(F, 9), tags=('appr', 'apprres'))
            c.create_rectangle(mcx - 70, y0 + 356, mcx + 70, y0 + 382, fill='#2e2412',
                               outline='#a8863c', tags=('appr', 'apprres', 'approk'))
            c.create_text(mcx, y0 + 369, text="\u786e\u5b9a", fill='#f0d890', anchor='center',
                          font=(F, 10, 'bold'), tags=('appr', 'apprres', 'approk'))
            c.tag_bind('approk', '<Button-1>', lambda e: self.appraise_result_close())
        elif ri is not None and 0 <= ri < len(self.bag):
            rit = self.bag[ri]
            if rit.get('app', False) and self.appr_reveal > 0:
                mleft = x0 + 220
                mright = x0 + w0 - 220
                mcx = x0 + w0 / 2
                af = rit.get('af') or []
                afg = rit.get('afg') or [1] * len(af)
                afv = rit.get('afv') or [''] * len(af)
                show = min(len(af), max(0, self.appr_reveal - 1))
                c.create_rectangle(mleft, y0 + 150, mright, y0 + 390, fill='#14100c',
                                   outline='#a8863c', width=2, tags=('appr', 'apprres'))
                c.create_text(mcx, y0 + 174, text="\u9274\u5b9a\u7ed3\u679c", fill=GOLD, anchor='center',
                              font=(F, 13, 'bold'), tags=('appr', 'apprres'))
                c.create_text(mcx, y0 + 202, text="\u88c5\u5907\u8bc4\u8bed %s\u3000%s" % (self.eq_comment(rit), fmtn(self.score(rit))), fill='#e0d8c4', anchor='center', font=(F, 10, 'bold'), tags=('appr', 'apprres'))
                c.create_text(mcx, y0 + 228, text="\u653b %d\u3000\u9632 %d\u3000\u8840 %s" % (rit['atk'], rit['df'],
                              fmtn(rit['hp'])), fill='#e0d8c4', anchor='center', font=(F, 9),
                              tags=('appr', 'apprres'))
                if not af:
                    c.create_text(mcx, y0 + 266, text="\u65e0\u8bcd\u6761", fill='#9ad0a0', anchor='center',
                                  font=(F, 9), tags=('appr', 'apprres'))
                for k2 in range(show):
                    an0 = af[k2]
                    if an0 not in AFFIX_NAME:
                        an0 = AFFIX_KD.get(an0, an0)
                    gr = afg[k2] if k2 < len(afg) else 1
                    tv = afv[k2] if k2 < len(afv) else ''
                    kd = AFFIX_NAME.get(af[k2], 'atk')
                    kdn = AFFIX_KD.get(kd, "\u653b\u51fb")
                    ry = y0 + 250 + k2 * 22
                    c.create_rectangle(mleft + 24, ry - 10, mright - 24, ry + 10,
                                       fill='#1b1712', outline='#5a4a2a',
                                       tags=('appr', 'apprres'))
                    c.create_text(mcx, ry,
                                  text="%s %s +%s\u3000%s" % (ROMAN[gr - 1], an0, tv, kdn),
                                  fill='#9ad0a0', anchor='center', font=(F, 9),
                                  tags=('appr', 'apprres'))
                if self.appr_reveal >= len(af) + 1:
                    c.create_rectangle(mcx - 70, y0 + 356, mcx + 70, y0 + 382, fill='#2e2412',
                                       outline='#a8863c', tags=('appr', 'apprres', 'approk'))
                    c.create_text(mcx, y0 + 369, text="\u786e\u5b9a", fill='#f0d890', anchor='center',
                                  font=(F, 10, 'bold'), tags=('appr', 'apprres', 'approk'))
                    c.tag_bind('approk', '<Button-1>', lambda e: self.appraise_result_close())
        c.tag_raise('appr')


    def toggle_synth(self):
        if not MAPS[self.map_i].get('func'):
            self.say("\u5408\u6210\u53ea\u5728\u767e\u5de5\u574a\u529f\u80fd\u5730\u56fe\u5f00\u653e")
            return
        self.show_synth = not getattr(self, 'show_synth', False)
        if not self.show_synth:
            self.cv.delete('sysp')
        self.draw_synth()

    def draw_synth(self):
        c = self.cv
        c.delete('sysp')
        if not getattr(self, 'show_synth', False):
            return
        x0, y0, w0, h0 = 150, 110, 860, 470
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0d0b08',
                           outline='#8a6b34', width=2, tags=('sysp',))
        c.create_text(x0, y0 - 18, text="\u88c5\u5907\u5408\u6210", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('sysp',))
        c.create_text(x0 + w0, y0 - 18, text="\u672a\u9274\u5b9a\u4ec5\u53ef\u664b\u54c1\uff1b\u5df2\u9274\u5b9a\u4ec5\u53ef\u8bcd\u6761\u5408\u6210",
                      fill=DIM, anchor='e', font=(F, 10), tags=('sysp',))
        rows = list(enumerate(self.bag))
        _svis = 12
        _soff = max(0, min(max(0, len(rows) - _svis), getattr(self, 'synth_off', 0)))
        self.synth_off = _soff
        srows = rows[_soff:_soff + _svis]
        if not rows:
            c.create_text(x0 + 20, y0 + 60, text="\u80cc\u5305\u6682\u65e0\u88c5\u5907",
                          fill='#6a6458', anchor='w', font=(F, 11), tags=('sysp',))
        for ridx, (i, it) in enumerate(srows):
            yy = y0 + 24 + ridx * 28
            sel = i in self.synth_sel
            app = it.get('app', False)
            rid = 'sy%d' % i
            c.create_rectangle(x0 - 2, yy - 12, x0 + w0 - 8, yy + 14,
                               fill='#14100c', outline=('#d0a878' if sel else ''),
                               tags=('sysp', rid))
            c.create_text(x0 + 6, yy, text="%s\u00b7%s +%d" % (QUAL[it['q']][0], EQUIP_N[it['slot']], it['lv']),
                          fill=QUAL[it['q']][1], anchor='w', font=(F, 10, 'bold'), tags=('sysp', rid))
            c.create_text(x0 + 180, yy, text="\u653b%d \u9632%d \u8840%s" % (it['atk'], it['df'], fmtn(it['hp'])),
                          fill='#e0d8c4', anchor='w', font=(F, 9), tags=('sysp', rid))
            status = "\u5df2\u9274\u5b9a\u00b7\u8bcd\u6761\u5408\u6210" if app else "\u672a\u9274\u5b9a\u00b7\u664b\u54c1\u5408\u6210"
            c.create_text(x0 + 360, yy, text=status, fill=(GOLD if app else DIM), anchor='w',
                          font=(F, 8), tags=('sysp', rid))
            c.create_text(x0 + w0 - 20, yy, text=("\u5df2\u9009" if sel else "\u70b9\u9009"),
                          fill=('#f0d890' if sel else '#6a6458'), anchor='e',
                          font=(F, 9), tags=('sysp', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, k=i: self.toggle_synth_sel(k))
        by = y0 + 376
        for bx, label, mode in ((x0 + 40, "\u5408\u6210\u8bcd\u6761", 'affix'),
                                (x0 + 330, "\u664b\u54c1\u5408\u6210", 'quality'),
                                (x0 + 620, "\u4e00\u952e\u5408\u6210", 'one')):
            rid = 'sybtn' + mode
            c.create_rectangle(bx, by, bx + 250, by + 36, fill='#2e2412',
                               outline='#a8863c', tags=('sysp', rid))
            c.create_text(bx + 125, by + 18, text=label, fill='#f0d890',
                          font=(F, 11, 'bold'), tags=('sysp', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, m=mode: self.synth_warn(m))
        c.create_text(x0 + 4, y0 + h0 - 24,
                      text="\u8bcd\u6761\u4e0a\u9650\uff1a\u54c1\u8d280\u4e3a2\u6761\uff0c\u6bcf\u9ad8\u4e00\u6863 +1\uff1b\u5408\u6210\u968f\u673a\u9009\u53d6\u53cc\u65b9\u8bcd\u6761",
                      fill='#6e6a62', anchor='w', font=(F, 9), tags=('sysp',))
        if self.synth_confirm:
            c.create_rectangle(x0 + 120, y0 + 318, x0 + w0 - 120, y0 + 424, fill='#1a1010',
                               outline='#e06a6a', width=2, tags=('sysp',))
            c.create_text(x0 + w0 / 2, y0 + 342, text="\u8b66\u544a\uff1a\u5408\u6210\u5c06\u6d88\u8017\u6240\u9009\u4e24\u4ef6\u88c5\u5907",
                          fill='#f0a0a0', anchor='center', font=(F, 12, 'bold'), tags=('sysp',))
            c.create_rectangle(x0 + 180, y0 + 372, x0 + 360, y0 + 408, fill='#3a1818',
                               outline='#e06a6a', tags=('sysp', 'syconfirm'))
            c.create_text(x0 + 270, y0 + 390, text="\u786e\u8ba4\u5408\u6210", fill='#f0d890',
                          font=(F, 11, 'bold'), tags=('sysp', 'syconfirm'))
            c.tag_bind('syconfirm', '<Button-1>', lambda e: self.synth_confirm_action())
            c.create_rectangle(x0 + w0 - 360, y0 + 372, x0 + w0 - 180, y0 + 408, fill='#221c16',
                               outline='#6a5230', tags=('sysp', 'sycancel'))
            c.create_text(x0 + w0 - 270, y0 + 390, text="\u53d6\u6d88", fill='#d8c68a',
                          font=(F, 11, 'bold'), tags=('sysp', 'sycancel'))
            c.tag_bind('sycancel', '<Button-1>', lambda e: self.synth_cancel())
        c.tag_raise('sysp')

    def toggle_synth_sel(self, i):
        if i in self.synth_sel:
            self.synth_sel.remove(i)
        else:
            if len(self.synth_sel) >= 2:
                self.synth_sel.pop(0)
            self.synth_sel.append(i)
        self.draw_synth()

    def synth_warn(self, mode):
        if not MAPS[self.map_i].get('func'):
            self.say("\u5408\u6210\u53ea\u5728\u767e\u5de5\u574a\u529f\u80fd\u5730\u56fe\u5f00\u653e")
            return
        self.synth_confirm = mode
        self.draw_synth()

    def synth_confirm_action(self):
        m = self.synth_confirm
        self.synth_confirm = None
        if m == 'one':
            self.synth_one(True)
        elif m:
            pair = self.synth_confirm_pair(m)
            if pair:
                self.synth_sel = pair
                self.do_synth(pair, m, True)

    def synth_cancel(self):
        self.synth_confirm = None
        self.draw_synth()

    def synth_pair(self, mode):
        groups = {}
        for i, it in enumerate(self.bag):
            ok = not it.get('app', False) if mode == 'quality' else bool(it.get('app', False))
            if ok:
                groups.setdefault(it['slot'], []).append(i)
        for idxs in groups.values():
            if len(idxs) >= 2:
                idxs.sort(key=lambda i: self.score(self.bag[i]))
                return idxs[:2]
        return None

    def synth_confirm_pair(self, mode):
        ok = []
        for i in self.synth_sel:
            if 0 <= i < len(self.bag):
                it = self.bag[i]
                if mode == 'quality' and not it.get('app', False):
                    ok.append(i)
                elif mode == 'affix' and it.get('app', False):
                    ok.append(i)
        if len(ok) >= 2:
            return ok[:2]
        return self.synth_pair(mode)

    def do_synth(self, pair, mode, force=False):
        if not MAPS[self.map_i].get('func'):
            self.say("\u5408\u6210\u53ea\u5728\u767e\u5de5\u574a\u529f\u80fd\u5730\u56fe\u5f00\u653e")
            return False
        if not pair or len(pair) < 2:
            self.say("\u8bf7\u5148\u9009\u62e9\u4e24\u4ef6\u540c\u90e8\u4f4d\u88c5\u5907")
            return False
        idxs = sorted(set(pair[:2]))
        if any(not (0 <= i < len(self.bag)) for i in idxs):
            return False
        a, b = self.bag[idxs[0]], self.bag[idxs[1]]
        if mode == 'quality' and (a.get('app', False) or b.get('app', False)):
            self.say("\u664b\u54c1\u5408\u6210\u4ec5\u53ef\u4f7f\u7528\u672a\u9274\u5b9a\u88c5\u5907")
            return False
        if mode == 'affix' and (not a.get('app', False) or not b.get('app', False)):
            self.say("\u8bcd\u6761\u5408\u6210\u4ec5\u53ef\u4f7f\u7528\u5df2\u9274\u5b9a\u88c5\u5907")
            return False
        if a['slot'] != b['slot']:
            self.say("\u5408\u6210\u9700\u540c\u4e00\u88c5\u5907\u4f4d")
            return False
        main, aux = (a, b) if self.score(a) >= self.score(b) else (b, a)
        if mode == 'quality' and max(main['q'], aux['q']) >= len(QUAL) - 1:
            self.say("\u5df2\u662f\u6700\u9ad8\u54c1\u8d28\uff0c\u65e0\u6cd5\u518d\u664b\u54c1")
            return False
        cost = 30 + main['q'] * 12 + aux['q'] * 12 + self.mtier() * 3
        if self.yuan < cost:
            self.say("\u5408\u6210\u9700 %d \u4e39\u5143\u3000\u5f53\u524d %s" % (cost, fmtn(self.yuan)))
            return False
        if not force:
            self.synth_confirm = mode
            self.draw_synth()
            return False
        self.synth_confirm = None
        res = dict(main)
        res['lv'] = min(ENH_CAP, max(main['lv'], aux['lv']))
        for k in ('atk', 'df', 'hp'):
            res[k] = int(max(main[k], aux[k]) + abs(aux[k] - main[k]) * 0.25)
        res['crit'] = round(min(0.75, main['crit'] + aux['crit'] * 0.5), 3)
        res['drain'] = round(min(0.5, main['drain'] + aux['drain'] * 0.5), 3)
        res['dmg'] = round(main['dmg'] + aux['dmg'] * 0.5, 3)
        if mode == 'quality':
            res['app'] = False
            res['af'] = []
            res['afg'] = []
            res['afv'] = []
            res['q'] = min(len(QUAL) - 1, max(main['q'], aux['q']) + 1)
            for k in ('atk', 'df', 'hp'):
                res[k] = int(res[k] * 1.15)
            for k in ('crit', 'drain', 'dmg'):
                res[k] = round(res[k] * 1.15, 3)
        else:
            res['app'] = True
            res['q'] = max(main['q'], aux['q'])
            cap = affix_cap(res['q'])
            pool = []
            for x in (main.get('af') or []) + (aux.get('af') or []):
                if x not in pool:
                    pool.append(x)
            random.shuffle(pool)
            res['af'] = [x for x in pool if x in AFFIX_NAME][:cap]
            dmap = {}
            for src_eq in (main, aux):
                sa = src_eq.get('af') or []
                sg = src_eq.get('afg') or []
                sv = src_eq.get('afv') or []
                for sj, sn in enumerate(sa):
                    if sn not in dmap:
                        dmap[sn] = (sg[sj] if sj < len(sg) else 1, sv[sj] if sj < len(sv) else '')
            res['afg'] = [dmap.get(n, (1, ''))[0] for n in res['af']]
            res['afv'] = [dmap.get(n, (1, ''))[1] for n in res['af']]
        keep = [it for n, it in enumerate(self.bag) if n not in set(idxs)]
        keep.append(res)
        self.bag = keep[:BAG_CAP]
        self.yuan -= cost
        self.reset_bag_panels()
        self.refresh_stats()
        self.save_game()
        self.refresh_bag_panels()
        self.say("\u5408\u6210\u5b8c\u6210\uff1a%s\u00b7%s +%d\uff0c\u8017 %d \u4e39\u5143"
                 % (QUAL[res['q']][0], EQUIP_N[res['slot']], res['lv'], cost))
        return True

    def synth_one(self, force=False):
        if not MAPS[self.map_i].get('func'):
            self.say("\u5408\u6210\u53ea\u5728\u767e\u5de5\u574a\u529f\u80fd\u5730\u56fe\u5f00\u653e")
            return
        made = 0
        for _ in range(50):
            pair = self.synth_pair('quality')
            mode = 'quality'
            if not pair:
                pair = self.synth_pair('affix')
                mode = 'affix'
            if not pair:
                break
            self.synth_sel = pair
            if not self.do_synth(pair, mode, True):
                return
            made += 1
        if made:
            self.say("\u4e00\u952e\u5408\u6210\u5b8c\u6210 %d \u6b21" % made)
        else:
            self.say("\u672a\u9274\u5b9a\u8d70\u664b\u54c1\uff0c\u5df2\u9274\u5b9a\u8d70\u8bcd\u6761\uff0c\u80cc\u5305\u6682\u65e0\u53ef\u5408\u6210\u540c\u90e8\u4f4d\u88c5\u5907")

    def appr_pick(self, kind, i):
        cur = getattr(self, 'appr_sel', None)
        self.appr_sel = None if cur == (kind, i) else (kind, i)
        self.draw_appraise()

    def appr_affix(self, name):
        kd = AFFIX_NAME.get(name, 'atk')
        self.toast("\u8bcd\u6761\u00b7%s" % name, AFFIX_KD.get(kd, "\u653b\u51fb") + "\u7c7b",
                   AFFIX_DESC.get(kd, ""))
        self.say("\u8bcd\u6761 %s\uff1a%s" % (name, AFFIX_DESC.get(kd, "")))

    def mk_add(self, nm):
        if not nm:
            return
        self.mk[nm] = self.mk.get(nm, 0) + 1
        n = self.mk[nm]
        for need, yuan in MK_MS:
            k = '%s|%d' % (nm, need)
            if n < need or k in self.mkc:
                continue
            self.mkc.append(k)
            self.yuan += yuan
            sub = "\u4e39\u5143 +%d" % yuan
            if need >= 800:
                self.grow += 0.005
                sub += "\u3000\u6dec\u4f53 +0.50%"
                self.refresh_stats()
            self.toast("\u5996 \u8c31", "%s \u65a9 %d" % (nm, need), sub)
            self.say("\u5996\u8c31\u3010%s\u3011\u65a9 %d\u3000%s" % (nm, need, sub))
        if getattr(self, 'show_folio', False):
            self.draw_folio()


    def toggle_pillf(self):
        self.show_pillf = not getattr(self, 'show_pillf', False)
        if not self.show_pillf:
            self.cv.delete('pillfp')
        self.draw_pillf()

    def pillf_scroll(self, dv):
        if not getattr(self, 'show_pillf', False):
            return
        self.pillf_off = max(0, getattr(self, 'pillf_off', 0) + int(dv))
        self.draw_pillf()

    def pill_desc(self, nm):
        if nm == WUJI:
            return "\u6c38\u4e45\u5c5e\u6027 +2.00%"
        if nm == SHEN_PILL:
            return "\u6c38\u4e45\u5c5e\u6027 +4.00%"
        if nm == "\u9020\u5316\u4e39":
            return "\u6c38\u4e45\u5c5e\u6027 +1.00%"
        if nm == "\u6df7\u5143\u4e39":
            return "\u6c38\u4e45\u5c5e\u6027 +3.00%"
        if nm == "\u70bc\u4f53\u4e39":
            return "\u6c38\u4e45\u5c5e\u6027 +0.50%"
        if nm == "\u500d\u7387\u4e39":
            return "\u6389\u843d\u500d\u7387 +1"
        if nm == "\u6d17\u9ad3\u4e39":
            return "\u4e39\u836f\u6bd2 -45"
        if nm == "\u7834\u5883\u4e39":
            return "\u653b3 \u96322 \u884012"
        fa, fd, fh = pill_flat(nm)
        return "\u653b%d \u9632%d \u8840%d" % (fa, fd, fh)

    def pill_rows(self):
        rows = []
        for nm, (_, _, col) in PILLS.items():
            rows.append((nm, col, self.inv.get(nm, 0), self.pill_desc(nm), YUAN.get(nm, 1)))
        rows.sort(key=lambda r: (0 if r[2] > 0 else 1, r[0]))
        return rows

    def draw_pillf(self):
        c = self.cv
        c.delete('pillfp')
        if not getattr(self, 'show_pillf', False):
            return
        rows = self.pill_rows()
        vis = 15
        off = max(0, min(getattr(self, 'pillf_off', 0), max(0, len(rows) - vis)))
        self.pillf_off = off
        x0, y0, w0, h0 = 200, 130, 800, 496
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0d0b08',
                           outline='#8a6b34', width=2, tags=('pillfp',))
        c.create_text(x0, y0 - 18, text="\u4e39\u836f\u56fe\u9274", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('pillfp',))
        c.create_text(x0 + w0, y0 - 18, text="R \u5173\u95ed  \u6eda\u8f6e\u7ffb\u9875", fill=DIM, anchor='e',
                      font=(F, 10), tags=('pillfp',))
        c.create_text(x0 + 10, y0 + 6, text="\u4e39\u836f", fill='#d0a878', anchor='w',
                      font=(F, 10, 'bold'), tags=('pillfp',))
        c.create_text(x0 + 190, y0 + 6, text="\u6301\u6709", fill='#d0a878', anchor='w',
                      font=(F, 10, 'bold'), tags=('pillfp',))
        c.create_text(x0 + 280, y0 + 6, text="\u4e39\u5143", fill='#d0a878', anchor='w',
                      font=(F, 10, 'bold'), tags=('pillfp',))
        c.create_text(x0 + 380, y0 + 6, text="\u529f\u6548", fill='#d0a878', anchor='w',
                      font=(F, 10, 'bold'), tags=('pillfp',))
        for i in range(vis):
            if off + i >= len(rows):
                break
            nm, col, held, desc, yuan = rows[off + i]
            yy = y0 + 30 + i * 28
            c.create_text(x0 + 10, yy, text=nm, fill=col, anchor='w', font=(F, 10, 'bold'),
                          tags=('pillfp',))
            c.create_text(x0 + 190, yy, text=str(held), fill=INK, anchor='w', font=(F, 10),
                          tags=('pillfp',))
            c.create_text(x0 + 280, yy, text=fmtn(yuan), fill=INK, anchor='w', font=(F, 10),
                          tags=('pillfp',))
            c.create_text(x0 + 380, yy, text=desc, fill='#9fb8a2', anchor='w', font=(F, 10),
                          tags=('pillfp',))
        _held = sum(r[2] for r in rows)
        c.create_text(x0 + 10, y0 + h0 - 24,
                      text="\u56fe\u9274 %d \u79cd  \u6301\u6709 %d \u9897  \u5df2\u670d %d \u9897" % (len(rows), _held, getattr(self, 'eaten', 0)),
                      fill='#c8b478', anchor='w', font=(F, 10), tags=('pillfp',))
        c.tag_raise('pillfp')

    def fol_rows(self):
        names = []
        for mp in MAPS:
            if mp.get('mob'):
                names.append(mp['mob'][0])
            if mp.get('boss'):
                names.append(mp['boss'][0])
        seen = set()
        rows = []
        for nm in names:
            if nm in seen:
                continue
            seen.add(nm)
            rows.append((nm, int(self.mk.get(nm, 0))))
        rows.sort(key=lambda v: (-v[1], v[0]))
        return rows

    def toggle_folio(self):
        self.show_folio = not getattr(self, 'show_folio', False)
        self.fol_off = 0
        self.draw_folio()

    def folio_scroll(self, dv):
        if not getattr(self, 'show_folio', False):
            return
        self.fol_off = max(0, getattr(self, 'fol_off', 0) + dv)
        self.draw_folio()

    def draw_folio(self):
        c = self.cv
        c.delete('folp')
        if not getattr(self, 'show_folio', False):
            return
        x0, y0, w0, h0 = 200, 130, 800, 496
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0d0b08',
                           outline='#8a6b34', width=2, tags=('folp',))
        c.create_text(x0, y0 - 18, text="\u5996\u3000\u8c31", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('folp',))
        c.create_text(x0 + w0, y0 - 18, text="L \u5173\u95ed\u3000\u6eda\u8f6e\u7ffb\u9875", fill=DIM, anchor='e',
                      font=(F, 10), tags=('folp',))
        rows = self.fol_rows()
        vis = 15
        off = max(0, min(getattr(self, 'fol_off', 0), max(0, len(rows) - vis)))
        self.fol_off = off
        got = 0
        total_kill = sum(cnt for _nm, cnt in rows)
        for i in range(vis):
            if off + i >= len(rows):
                break
            nm, cnt = rows[off + i]
            if cnt:
                got += 1
            yy = y0 + 24 + i * 29
            nxt = 0
            nxt_yuan = 0
            for need, yuan in MK_MS:
                if cnt < need:
                    nxt = need
                    nxt_yuan = yuan
                    break
            c.create_text(x0 + 10, yy, text=nm, fill=('#e0d6bc' if cnt else '#6a6458'),
                          anchor='w', font=(F, 10, 'bold'), tags=('folp',))
            c.create_text(x0 + 150, yy, text=("\u65a9 " + fmts(cnt)) if cnt else "\u672a\u65a9",
                          fill='#c8b478', anchor='w', font=(F, 9), tags=('folp',))
            c.create_rectangle(x0 + 240, yy - 5, x0 + 540, yy + 5, fill='#1a1610',
                               outline='#3a2f1c', tags=('folp',))
            frac = 1.0 if not nxt else min(1.0, cnt / float(nxt))
            if frac > 0:
                c.create_rectangle(x0 + 240, yy - 5, x0 + 240 + 300 * frac, yy + 5,
                                   fill='#8a6b34', outline='', tags=('folp',))
            c.create_text(x0 + 556, yy, text=("\u5df2\u6ee1" if not nxt else "\u4e0b\u4e00\u6863 %d \u5956 %d" % (nxt, nxt_yuan)),
                          fill=('#7fae94' if not nxt else '#9a9080'), anchor='w',
                          font=(F, 9), tags=('folp',))
        c.create_text(x0 + 10, y0 + h0 - 24,
                      text="\u56fe\u9274 %d/%d\u3000\u603b\u65a9 %s\u3000\u6bcf\u65a9\u6ee1\u4e00\u6863\u5f97\u4e39\u5143\uff0c\u65a9\u6ee1 800 \u989d\u5916\u6dec\u4f53" % (got, len(rows), fmtn(total_kill)),
                      fill='#c8b478', anchor='w', font=(F, 10), tags=('folp',))
        c.tag_raise('folp')

    def toggle_events(self):
        self.show_ev = not getattr(self, 'show_ev', False)
        self.ev_off = 0
        self.draw_events()

    def draw_events(self):
        c = self.cv
        c.delete('evp')
        if not getattr(self, 'show_ev', False):
            return
        x0, y0, w0, h0 = 190, 140, 820, 470
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0d0b08',
                           outline='#8a6b34', width=2, tags=('evp',))
        c.create_text(x0, y0 - 18, text="\u4e8b \u4ef6 \u7c3f", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('evp',))
        c.create_text(x0 + w0, y0 - 18, text="ESC \u5173\u95ed\u3000\u6eda\u8f6e\u7ffb\u9875", fill=DIM, anchor='e',
                      font=(F, 10), tags=('evp',))
        rows = self.log[getattr(self, 'ev_off', 0):getattr(self, 'ev_off', 0) + 16]
        if not rows:
            c.create_text(x0 + 4, y0 + 10, text="\u6682\u65e0\u4e00\u4e8b", fill='#6a6458', anchor='w',
                          font=(F, 10), tags=('evp',))
        for i, s2 in enumerate(rows):
            c.create_text(x0 + 4, y0 + 8 + i * 26, text="%02d\u3000%s" % (
                getattr(self, 'ev_off', 0) + i + 1, s2), fill='#d6d2c8', anchor='w',
                font=(F, 9), tags=('evp',))
        c.create_text(x0 + 4, y0 + h0 - 22, text="\u5171 %d \u6761\u3000\u5f53\u524d\u7b2c %d \u9875"
                      % (len(self.log), getattr(self, 'ev_off', 0) // 16 + 1),
                      fill='#8f8a7e', anchor='w', font=(F, 9), tags=('evp',))
        for txt, dx, act in (("\u4e0a\u4e00\u9875", 600, self.ev_page), ("\u4e0b\u4e00\u9875", 700, self.ev_page)):
            rid = 'evb' + txt
            c.create_rectangle(x0 + dx, y0 + h0 - 34, x0 + dx + 80, y0 + h0 - 10,
                               fill='#2e2412', outline='#a8863c', tags=('evp', rid))
            c.create_text(x0 + dx + 40, y0 + h0 - 22, text=txt, fill='#f0d890',
                          font=(F, 10), tags=('evp', rid))
        c.tag_bind('evb\u4e0a\u4e00\u9875', '<Button-1>', lambda e: self.ev_page(-1))
        c.tag_bind('evb\u4e0b\u4e00\u9875', '<Button-1>', lambda e: self.ev_page(1))
        c.tag_raise('evp')

    def ev_page(self, d):
        mx = max(0, ((len(self.log) - 1) // 16) * 16)
        self.ev_off = max(0, min(mx, getattr(self, 'ev_off', 0) + d * 16))
        self.draw_events()

    def toggle_char(self):
        self.show_char = not self.show_char
        self.draw_char()

    def eq_txt(self, it):
        v = []
        if it['atk']:
            v.append("\u653b+%d" % it['atk'])
        if it['df']:
            v.append("\u9632+%d" % it['df'])
        if it['hp']:
            v.append("\u8840+%s" % fmtn(it['hp']))
        if it['crit']:
            v.append("\u66b4+%.1f%%" % (it['crit'] * 100))
        if it['drain']:
            v.append("\u5438+%.1f%%" % (it['drain'] * 100))
        if it['dmg']:
            v.append("\u4f24+%.1f%%" % (it['dmg'] * 100))
        base = ' '.join(v) or "\u65e0\u8bcd\u6761"
        af = it.get('af') or []
        return base + ("\uff5c" + "\u00b7".join(af[:4]) if af else '')

    def draw_char(self):
        c = self.cv
        c.delete('charp')
        if not self.show_char:
            return
        atk, df, mh, pr = self.st
        x0, y0, w0, h0 = 118, 130, 906, 474
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0d0b08',
                           outline='#8a6b34', width=2, tags=('charp',))
        c.create_text(x0, y0 - 18, text="\u4e3b \u89d2 \u8be6 \u60c5", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('charp',))
        c.create_text(x0 + w0, y0 - 18, text="O \u5173\u95ed\u3000\u6570\u503c\u5b9e\u65f6\u5237\u65b0", fill=DIM,
                      anchor='e', font=(F, 10), tags=('charp',))
        c.create_text(x0 + 4, y0 + 4, text="\u65e0\u540d\u6563\u4fee", fill='#f6efdc', anchor='w',
                      font=(F, 19, 'bold'), tags=('charp',))
        c.create_text(x0 + 4, y0 + 32, text="%s\u3000\u6218\u529b %s"
                      % (REALM[min(self.tier, len(REALM) - 1)], fmtn(self.power())),
                      fill='#e8d08a', anchor='w', font=(F, 12, 'bold'), tags=('charp',))
        lw, lx = 400, x0 + 4
        ly = y0 + 58
        req = exp_req(self.tier)
        c.create_text(lx, ly, text="\u5883\u754c", fill=DIM, anchor='w', font=(F, 9), tags=('charp',))
        c.create_rectangle(lx + 70, ly - 6, lx + 270, ly + 6, fill='#191512',
                           outline='#3a2e1a', tags=('charp',))
        c.create_rectangle(lx + 70, ly - 6, lx + 70 + 200 * min(1.0, self.exp / req), ly + 6,
                           fill='#4a7a3a', outline='', tags=('charp',))
        c.create_text(lx + 170, ly, text='%s / %s' % (fmtn(self.exp), fmtn(req)),
                      fill='#d8d2c0', font=(F, 8), tags=('charp',))
        c.create_text(lx + 290, ly, text="\u6c14\u8840", fill=DIM, anchor='w', font=(F, 9),
                      tags=('charp',))
        c.create_rectangle(lx + 330, ly - 6, lx + lw, ly + 6, fill='#191512',
                           outline='#3a2e1a', tags=('charp',))
        c.create_rectangle(lx + 330, ly - 6,
                           lx + 330 + (lw - 330) * max(0.0, min(1.0, self.hp / max(1, mh))),
                           ly + 6, fill='#b83c34', outline='', tags=('charp',))
        c.create_text(lx + (330 + lw) / 2, ly, text='%s / %s' % (fmtn(max(0, self.hp)), fmtn(mh)),
                      fill='#f0e0d8', font=(F, 8), tags=('charp',))
        pet_txt = "\u672a\u643a\u5e26"
        if self.pet and self.pets.get(self.pet):
            plv = self.pets[self.pet]
            for pn, pc, pk, pp in PETS:
                if pn == self.pet:
                    pet_txt = "%s Lv%d\u3000%s +%.1f%%" % (
                        pn, plv, {'atk': "\u653b", 'df': "\u9632", 'hp': "\u8840", 'crit': "\u66b4"}[pk],
                        min(0.6, pp * plv) * 100)
                    break
        rows = [("\u653b\u51fb", fmtn(atk)), ("\u9632\u5fa1", fmtn(df)), ("\u66b4\u51fb\u7387", '%.1f%%' % (self.crit * 100)),
                ("\u5438\u8840", '%.1f%%' % (self.drain * 100)), ("\u4f24\u5bb3\u52a0\u6210", '+%.1f%%' % (self.dmgk * 100)),
                ("\u4e39\u5143", fmtn(self.yuan)), ("\u4e39\u836f\u5e93\u5b58", "%s / %s" % (fmtn(sum(self.inv.values())), fmtn(PILL_CAP))),
                ("\u884c\u56ca", "%d / %d\u3000\u88c5\u5907 %d / 6" % (len(self.bag), BAG_CAP, sum(1 for x in self.equip if x))),
                ("\u672a\u9274\u5b9a", str(sum(1 for x in self.bag if not x.get('app', False)))),
                ("\u6dec\u4f53\u52a0\u6210", '+%.2f%%' % (self.grow * 100)),
                ("\u8d5b\u5b63\u52a0\u6210", '+%.1f%%' % (self.sea_buff * 100)),
                ("\u6389\u843d\u500d\u7387", "x%.1f\u3000\u670d%d\u3000\u5305%d"
                 % (self.rate(), self.mul_n, self.inv.get("\u500d\u7387\u4e39", 0))),
                ("\u670d\u4e39\u57fa\u7840", "\u653b+%s \u9632+%s \u8840+%s"
                 % (fmtn(getattr(self, 'fatk', 0)), fmtn(getattr(self, 'fdf', 0)),
                    fmtn(getattr(self, 'fhp', 0)))),
                ("\u57fa\u7840\u5c5e\u6027\u4e0a\u9650", "%s%s" % (fmtn(self.base_cap()),
                                     "\uff08\u5df2\u5c01\u9876\uff0c\u53ea\u80fd\u5403\u5c5e\u6027\u4e39\uff09"
                                     if getattr(self, 'base_full', False) else '')),
                ("\u5403\u4e39\u6536\u76ca", "x%.2f\u3000\u8f6e\u56de%d\u70b9" % (1 + 0.05 * self.lun, self.lun)),
                ("\u6bd2\u6297", "%d%%\u3000\u4e0a\u9650 %d" % (int(100 * self.poison / max(1, poison_cap(self.tier))),
                                            poison_cap(self.tier))),
                ("\u7ecf\u8109\u6bd2", '%d / %d' % (self.poison, poison_cap(self.tier))),
                ("\u5f3a\u5ea6", '%d%%' % int(pr * 100)),
                ("\u6240\u5728\u5730\u56fe", "%s %d\u7ea7" % (MAPS[self.map_i]['name'], self.map_i + 1)),
                ("\u5f53\u524d\u8d5b\u5b63", "%s\u3000\u4f59 %d \u5929" % (self.sea_nm or season_info()[1], self.sea_days)),
                ("\u7075\u5ba0", pet_txt),
                ("\u4efb\u52a1\u8fdb\u5ea6", '%d / %d' % (len(self.tqd), len(TASKS))),
                ("\u7075\u5149\u52a9\u6218", "\u65a9\u5996 %d\u3000\u672c\u5b63\u670d\u4e39 %d" % (self.sea_ling, self.sea_eat)),
                ("\u6218\u7ee9", "\u65a9%s\u00b7\u7206%s" % (fmtn(self.kills), fmtn(self.drops))),
                ("\u6700\u9ad8\u5854\u5c42", "\u7b2c %d \u5c42 \u00b7 \u767b\u5854 %d \u6b21" % (self.tw_best, getattr(self, 'tw_clear_n', 0))),
                ("\u5b58\u7eed\u65f6\u957f", self.play_txt())]
        half = (len(rows) + 1) // 2
        for i, (k, v) in enumerate(rows):
            cx = lx if i < half else lx + 226
            ry = y0 + 88 + (i % half) * 21
            c.create_text(cx, ry, text=k, fill=DIM, anchor='w', font=(F, 9), tags=('charp',))
            c.create_text(cx + 88, ry, text=v, fill=INK, anchor='w', font=(F, 9),
                          tags=('charp',))
        rx = x0 + 470
        c.create_text(rx, y0 + 4, text="\u88c5 \u5907", fill=GOLD, anchor='w', font=(F, 12, 'bold'),
                      tags=('charp',))
        c.create_text(rx + 320, y0 + 6, text='%d / 6' % len([1 for it in self.equip if it]),
                      fill=DIM, anchor='e', font=(F, 9), tags=('charp',))
        for i in range(6):
            ry = y0 + 30 + i * 22
            it = self.equip[i] if i < len(self.equip) else None
            if not it:
                c.create_text(rx, ry, text="%s\u3000\u7a7a" % EQUIP_N[i], fill='#6a6458',
                              anchor='w', font=(F, 9), tags=('charp',))
                continue
            c.create_text(rx, ry, text="%s\u00b7%s +%d\u9636%s" % (QUAL[it['q']][0], EQUIP_N[it['slot']],
                                                       it['lv'], ROMAN[int(it.get('rt', 0)) - 1] if it.get('rt', 0) else '-'),
                          fill=QUAL[it['q']][1], anchor='w', font=(F, 10, 'bold'),
                          tags=('charp',))
            c.create_text(rx + 130, ry, text=self.eq_txt(it), fill='#b9b2a2', anchor='w',
                          font=(F, 8), tags=('charp',))
        c.create_text(rx, y0 + 172, text="\u4e39 \u836f", fill=GOLD, anchor='w', font=(F, 12, 'bold'),
                      tags=('charp',))
        inv = [(n, self.inv[n]) for n in self.inv if self.inv.get(n)][:9]
        if not inv:
            c.create_text(rx, y0 + 194, text="\u56ca\u4e2d\u7a7a\u7a7a", fill='#6a6458', anchor='w',
                          font=(F, 9), tags=('charp',))
        for i, (n, k) in enumerate(inv):
            c.create_text(rx + (i % 3) * 150, y0 + 194 + (i // 3) * 22,
                          text="%s \u00d7%d" % (n, k), fill='#c8b478', anchor='w',
                          font=(F, 9), tags=('charp',))
        c.create_text(rx, y0 + 268, text="\u526f \u672c \u4e0e \u56fe \u9274", fill=GOLD, anchor='w',
                      font=(F, 12, 'bold'), tags=('charp',))
        infos = ["\u79d8\u5883\u901a\u5173 %d \u6b21" % self.dg_clear,
                 "BOSS \u9996\u6740 %d / %d \u56fe" % (len(self.boss_kill), len(MAPS)),
                 "\u9274\u5b9d %s \u4ef6" % fmtn(self.ident_n),
                 "\u7075\u5ba0 %d \u53ea" % len(self.pets),
                 "\u8d5b\u5b63\u70b9\u6570 %s" % fmtn(self.sea)]
        for i, s in enumerate(infos):
            c.create_text(rx + (i % 3) * 150, y0 + 290 + (i // 3) * 22, text=s, fill=INK,
                          anchor='w', font=(F, 9), tags=('charp',))
        c.create_text(x0 + 4, y0 + h0 - 20, text="\u5c5e\u6027\u53d7\u88c5\u5907\u3001\u6dec\u4f53\u3001\u8d5b\u5b63\u4e0e\u7075\u5ba0\u52a0\u6210\u5f71\u54cd\uff1bO \u6216 ESC \u5173\u95ed",
                      fill='#6e6a62', anchor='w', font=(F, 9), tags=('charp',))
        c.tag_raise('charp')

    def set_bonus(self):
        cnt = {}
        for it in self.equip:
            if it:
                cnt[it['q']] = cnt.get(it['q'], 0) + 1
        b = 0.0
        for q, n in cnt.items():
            if n >= 4:
                b = max(b, 0.12)
            elif n >= 2:
                b = max(b, 0.06)
        return b

    def stats(self):
        cnt = {}
        sb = 0.0
        t = self.tier
        if t <= 16:
            batk, bdf, bhp = 12 + t * 2.0, 3 + t * 1.0, 100 + t * 45.0
        else:
            f = 1.5 ** (t - 16)
            batk, bdf, bhp = 44 * f, 19 * f, 820 * f
        lm = 1.0
        atk0, df0, hp0 = batk * lm, bdf * lm, bhp * lm
        atk0 += getattr(self, 'fatk', 0)
        df0 += getattr(self, 'fdf', 0)
        hp0 += getattr(self, 'fhp', 0)
        eA = eD = eH = 0.0
        crit = drain = dmg = 0.0
        if getattr(self, 'crit_t', 0.0) > 0:
            crit += self.crit_buff
        for it in self.equip:
            if not it:
                continue
            cnt[it['q']] = cnt.get(it['q'], 0) + 1
            rt = it.get('rt', 0)
            m = (1 + it['lv'] * 0.06) * (1 + rt * 0.18) * (1 + sb)
            eA += it['atk'] * m
            eD += it['df'] * m
            eH += it['hp'] * m
            crit += it['crit'] * (1 + it['lv'] * 0.05) * (1 + rt * 0.12)
            drain += it['drain'] * (1 + it['lv'] * 0.05) * (1 + rt * 0.12)
            dmg += it['dmg'] * (1 + it['lv'] * 0.05) * (1 + rt * 0.12)
        for _q, _n in cnt.items():
            if _n >= 4:
                sb = max(sb, 0.12)
            elif _n >= 2:
                sb = max(sb, 0.06)
        g = (1 + self.grow) * (1 + getattr(self, 'sea_buff', 0.0))
        atk0 *= g
        df0 *= g
        hp0 *= g
        cap = self.base_cap()
        bv = atk0 * 9 + df0 * 7 + hp0 * 0.45
        if bv > cap:
            self.base_full = True
            k = cap / bv
            atk0 *= k
            df0 *= k
            hp0 *= k
        else:
            self.base_full = False
        atk = atk0 + eA * g
        df = df0 + eD * g
        hp = hp0 + eH * g
        if getattr(self, 'weak', 0) > 0:
            atk *= 0.9
        if self.pet and self.pets.get(self.pet):
            lv = self.pets[self.pet]
            _pd = PET_MAP.get(self.pet)
            if _pd:
                _, _, pk, pp = _pd
                b = min(0.6, pp * lv)
                if pk == 'atk':
                    atk *= 1 + b
                elif pk == 'df':
                    df *= 1 + b
                elif pk == 'hp':
                    hp *= 1 + b
                elif pk == 'crit':
                    crit += b
                elif pk == 'drain':
                    drain += b
                elif pk == 'dmg':
                    dmg += b
        p = self.poison / poison_cap(self.tier)
        if p >= 0.7:
            atk *= 0.85
        self.sb = sb
        self.crit = min(0.75, crit)
        self.drain = min(0.5, drain)
        self.dmgk = dmg
        return int(atk), int(df), int(hp), p

    def refresh_stats(self):
        self.st = self.stats()
        self.maxhp = self.st[2]
        return self.st

    def base_cap(self):
        lp = int(getattr(self, 'lun_pow', 50000))
        return lp * 100 + lp * 2 * getattr(self, 'bcp', 0)

    def raw_power(self):
        atk, df, hp, pr = self.st
        return int(atk * 9 + df * 7 + hp * 0.45)

    def power(self):
        return self.raw_power()

    def reset_bag_panels(self):
        self.cancel_appr_timer()
        self.synth_sel = []
        self.synth_confirm = None
        self.appr_sel = None
        self.appr_result = None
        self.appr_summary = None
        self.appr_reveal = 0
        self.appr_off = 0
        self.bag_detail_i = None

    def refresh_bag_panels(self):
        if getattr(self, 'bag_open', False):
            self.draw_bag()
        if getattr(self, 'show_appr', False):
            self.draw_appraise()
        if getattr(self, 'show_synth', False):
            self.draw_synth()

    def score_parts(self, it):
        sb = getattr(self, 'sb', None)
        if sb is None:
            sb = self.set_bonus()
        rt = it.get('rt', 0)
        m = (1 + it['lv'] * 0.06) * (1 + rt * 0.18) * (1 + sb)
        base = int((it['atk'] * 9 + it['df'] * 7 + it['hp'] * 0.45) * m)
        ag = it.get('afg') or [1] * len(it.get('af') or [])
        rank = sum(ag) if ag else 0
        return base, rank * 2, base + rank * 2

    def slot_gap(self, it, bs=None, cbs=None):
        cur = self.equip[it['slot']]
        if not cur:
            return '\u7a7a', 0
        if bs is None:
            bs = self.score(it)
        if cbs is None:
            cbs = self.score(cur)
        d = bs - cbs
        if d > 0:
            return '\u80dc', d
        if d < 0:
            return '\u900a', d
        return '\u5e73', 0

    def score(self, it):
        _, _, total = self.score_parts(it)
        return total

    def eq_comment(self, it):
        af = it.get('af') or []
        ag = it.get('afg') or []
        base = QUAL[it['q']][2] * (1 + self.mtier() * 0.55)
        stat = it['atk'] + it['df'] + it['hp'] * 0.45 + (it['crit'] + it['drain'] + it['dmg']) * 1000
        p = it['q'] * 2 + len(af) * 8 + sum(ag) * 2 + min(15, stat / max(1, base))
        if p >= 70:
            return '\u4eba\u4e0a\u4eba'
        if p >= 52:
            return '\u592f\u4e2d\u592f'
        if p >= 36:
            return '\u5b9d\u4e2d\u5b9d'
        if p >= 18:
            return '\u5e73\u4e2d\u5e73'
        return '\u51e1\u4e2d\u51e1'

    def make_eq(self, q, tier, slot, identified=False):
        mult = QUAL[q][2] * (1 + tier * 0.55)
        it = {'slot': slot, 'q': q, 'lv': 0, 'rt': 0, 'atk': 0, 'df': 0, 'hp': 0,
              'crit': 0.0, 'drain': 0.0, 'dmg': 0.0, 'app': bool(identified), 'af': [],
              'afg': [], 'afv': []}
        if slot == 0:
            it['atk'] = max(1, int(4 * mult))
        elif slot == 1:
            it['df'] = max(1, int(3 * mult))
        elif slot == 2:
            it['hp'] = max(2, int(22 * mult))
        elif slot == 3:
            it['crit'] = round(0.035 * mult, 3)
        elif slot == 4:
            it['drain'] = round(0.028 * mult, 3)
        else:
            it['dmg'] = round(0.022 * mult, 3)
        n = 1 + (1 if q >= 5 else 0) + (1 if q >= 10 else 0)
        for _ in range(n):
            k = random.random()
            if k < 0.34:
                it['atk'] += max(1, int(2 * mult))
            elif k < 0.62:
                it['df'] += max(1, int(1.5 * mult))
            elif k < 0.82:
                it['hp'] += max(1, int(10 * mult))
            elif k < 0.92:
                it['crit'] += round(0.012 * mult, 3)
            else:
                it['dmg'] += round(0.012 * mult, 3)
        return it

    def map_gate(self, i):
        m = MAPS[i]
        if self.power() < m['req']:
            if getattr(self, 'base_full', False):
                return ("\u57fa\u7840\u5c5e\u6027\u5df2\u5230\u4e0a\u9650 %s\u3000\u53ea\u80fd\u5403\u5c5e\u6027\u4e39\u6216\u8f6e\u56de\uff1a%s \u9700 %s"
                        % (fmtn(self.base_cap()), m['name'], fmtn(m['req'])))
            return "\u6218\u529b\u4e0d\u8db3\uff1a%s \u9700 %s" % (m['name'], fmtn(m['req']))
        if m.get('lun_req') and self.lun_n < m['lun_req']:
            return "%s \u9700\u8f6e\u56de %d \u6b21\u624d\u80fd\u8fdb\u3000\u5f53\u524d %d \u6b21" % (m['name'], m['lun_req'], self.lun_n)
        if m.get('tier_need') and self.tier < m['tier_need'] - 1:
            return "%s \u9700\u5883\u754c\u7b2c %d \u5c42\u3000\u5f53\u524d\u7b2c %d \u5c42" % (m['name'], m['tier_need'], self.tier + 1)
        if not self.sea_open(i):
            sn2, nm2, d2 = season_info()
            return ("%s \u662f %s \u9650\u5b9a\u56fe\u3000\u672c\u5b63 %s \u53ea\u5269 %d \u5929\uff0c\u9519\u8fc7\u7b49\u4e0b\u5b63"
                    % (m['name'], m.get('season', ''), nm2, d2))
        return ''

    def fix_map(self):
        self.refresh_stats()
        if not self.map_gate(self.map_i):
            return False
        best = 0
        for k in range(len(MAPS)):
            if MAPS[k].get('dg') or MAPS[k].get('func') or k == TOWER_I:
                continue
            if not self.map_gate(k):
                best = k
        self.map_i = best
        self.px, self.py = WORLD_W // 2, WORLD_H // 2
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        return True

    def goto_map(self, i):
        if i == self.map_i:
            return
        self.refresh_stats()
        m = MAPS[i]
        bad = self.map_gate(i)
        if bad:
            self.say(bad)
            return
        if getattr(self, 'inst', None):
            self.inst_clear()
        self.map_i = i
        self.music_switch(0 if m.get('ti', i) < 6 else (1 if m.get('ti', i) < 26 else 2))
        if m.get('season') and self.sea_days >= 27:
            self.sea_op = 1
        self.eq_open = False
        self.bag_open = False
        self.show_map = False
        if getattr(self, 'show_info', False):
            self.show_info = False
            self.cv.delete('mapi')
        self.idle = False
        self.px, self.py = WORLD_W // 2, WORLD_H // 2
        self.pet_x, self.pet_y = self.px, self.py
        self.enemies = []
        self.items = []
        self.texts = []
        self.fx = []
        self.shake = 0.0
        self.dmg_flash = 0.0
        self.stop_t = 0.0
        self.wv_t = 2.0
        self.wv_left = 0
        self.wv_acc = 0.0
        self.boss_t = 5.0
        self.paused = False
        self.cv.delete('all')
        self.refresh_stats()
        self.bkey = None
        self.build_world()
        self.say("\u8fdb\u5165 " + m['name'])

    def sea_open(self, i):
        nm = MAPS[i].get('season')
        return (not nm) or nm == season_info()[1]

    def cmd_dg(self):
        if self.inst and self.inst['kind'] == 'dg':
            self.inst_clear()
            self.say("\u79bb\u5f00\u79d8\u5883")
        else:
            self.inst_start('dg')

    def cmd_tw(self):
        if self.map_i != TOWER_I:
            self.goto_map(TOWER_I)
            if self.map_i != TOWER_I:
                return
            self.say("\u901a\u5929\u5854\uff1aV \u5f00\u59cb\u722c\u5854")
            return
        if self.inst and self.inst['kind'] == 'tw':
            self.inst_clear()
            self.say("\u79bb\u5f00\u901a\u5929\u5854")
        else:
            self.inst_start('tw')

    def toggle_idle(self):
        if MAPS[self.map_i].get('tower'):
            self.say("\u901a\u5929\u5854\u5185\u4e0d\u53ef\u6302\u673a\u3000\u6302\u673a\u6c60\u53ea\u5728\u91ce\u5916\u5730\u56fe")
            return
        if MAPS[self.map_i].get('func'):
            self.say("\u767e\u5de5\u574a\u4e0d\u8bbe\u6302\u673a\u6c60\u3000\u51fa\u574a\u5230\u91ce\u5916\u5730\u56fe\u518d\u6302\u673a")
            return
        self.idle = not self.idle
        if self.idle:
            if not any(not e.get('boss') for e in self.enemies):
                self.wv_left = self.wv_n
                self.wv_acc = 0.32
                self.mark_spring(True)
            self.idle_yuan_t = 0.0
            self.idle_p = 0.0
            self.say("\u5f00\u59cb\u6302\u673a\uff1a\u81ea\u52a8\u56de\u6c60\u3001\u81ea\u52a8\u51fb\u6740\u4e0e\u5f97\u4e39")
        else:
            self.say("\u505c\u6b62\u6302\u673a")

    def toggle_pause(self):
        self.paused = not self.paused
        self.say("\u5df2\u6682\u505c\u3000\u518d\u70b9\u7ee7\u7eed" if self.paused else "\u7ee7\u7eed")

    def eat_quick(self):
        for n in ("\u51dd\u5143\u4e39", "\u805a\u6c14\u4e39", "\u5f15\u6c14\u4e39"):
            if self.inv.get(n):
                self.eat(n)
                return
        self.say("\u8eab\u4e0a\u6ca1\u6709\u51dd\u5143/\u805a\u6c14/\u5f15\u6c14\u4e39")

    def scrap_all(self):
        keep = []
        n = 0
        y = 0
        for it in self.bag:
            cur = self.equip[it['slot']]
            if it.get('app', False) and cur and self.score(it) <= self.score(cur):
                y += 2 + it['q'] * 3
                n += 1
            else:
                keep.append(it)
        self.bag[:] = keep
        self.yuan += y
        self.reset_bag_panels()
        self.refresh_bag_panels()
        if n:
            self.save_game()
        self.say("\u5206\u89e3\u5f31\u88c5 %d \u4ef6\u3000\u4e39\u5143 +%d" % (n, y))

    def wipe_bag(self):
        now = time.time()
        if not self.bag:
            self.say("\u80cc\u5305\u91cc\u6ca1\u6709\u88c5\u5907\u53ef\u9500\u6bc1")
            return
        if getattr(self, 'wipe_t', 0.0) and now - self.wipe_t < 3.0:
            n = len(self.bag)
            gain = sum(2 + it['q'] * 3 for it in self.bag)
            self.bag = []
            self.yuan += gain
            self.wipe_t = 0.0
            self.reset_bag_panels()
            if self.bag_open:
                self.cv.delete('bagp')
                self.bag_open = False
                self.toggle_bag()
            self.refresh_bag_panels()
            self.save_game()
            self.say("\u9500\u6bc1 %d \u4ef6\u88c5\u5907\u3000\u4e39\u5143 +%s" % (n, fmtn(gain)))
            return
        self.wipe_t = now
        self.say("\u518d\u6309\u4e00\u6b21 I \u9500\u6bc1\u80cc\u5305\u5168\u90e8 %d \u4ef6\u88c5\u5907\uff08\u4e0d\u53ef\u6062\u590d\uff09" % len(self.bag))

    def draw_actbar(self):
        c = self.cv
        c.delete('actb')
        items = [("\u70bc\u4e39", 'Q', self.melt),
                 ("\u670d\u4e39", 'Z', self.eat_quick), ("\u6302\u673a", 'H', self.toggle_idle),
                 ("\u6682\u505c", '', self.toggle_pause), ("\u4e00\u952e\u7194\u4e39", '', self.melt_all),
                 ("\u5206\u89e3\u5f31\u88c5", '', self.scrap_all), ("\u4e00\u952e\u670d\u4e39", '', self.eat_all),
                 ("\u7075\u5149 \u672a\u89e3\u9501", '', self.ling_act),
                 ("\u5feb\u6377\u952e", 'U', self.toggle_keys),
                 ("\u5996\u8c31", 'L', self.toggle_folio)]
        bw, bh, gap = 84, 26, 6
        x, y = 20, H - 88
        for i, (lb, key, cmd) in enumerate(items):
            xx = x + i * (bw + gap)
            rid = 'ab%d' % i
            c.create_rectangle(xx, y, xx + bw, y + bh, fill='#1b1712', outline='#5a4828',
                               tags=('actb', rid))
            if i != len(items) - 1:
                c.create_text(xx + bw / 2, y + bh / 2,
                              text=(lb if not key else '%s %s' % (lb, key)),
                              fill='#c8b88a', font=(F, 10), tags=('actb', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, f=cmd: f())
            if i == len(items) - 1:
                self.ab_ling = c.create_text(xx + bw / 2, y + bh / 2, text='',
                                             fill='#8ad0b0', font=(F, 10), tags=('actb', rid))
        c.tag_raise('actb')

    def ling_act(self):
        if not getattr(self, 'ling_unlocked', False):
            cost = 800
            if self.yuan < cost:
                self.say("\u7075\u5149\u672a\u89e3\u9501\u3000\u9700 %d \u4e39\u5143\uff08\u6253\u602a\u3001\u5356\u4e39\u3001\u62bd\u5956\u53ef\u5f97\uff09" % cost)
                return
            self.yuan -= cost
            self.ling_unlocked = True
            self.ling_use = 1
            self.sea_ling_use = getattr(self, 'sea_ling_use', 0) + 1
            self.ling_n = getattr(self, 'ling_n', 0) + 1
            self.ling_on = True
            self.ling_cd = 0.0
            self.say("\u7075\u5149\u5df2\u89e3\u9501\uff1a\u4e0d\u518d\u653b\u51fb\u5996\u517d\uff0c\u670d\u4e39\u6536\u76ca +25%\uff1b\u5f00\u542f/\u5173\u95ed\u53ea\u5f71\u54cd\u670d\u4e39\u6536\u76ca\u3002")
            self.sfx('ling')
            self.spark(self.px, self.py, 16, '#7be0d8')
            self.save_game()
            return
        if not self.ling_on:
            self.ling_on = True
            self.sea_ling_use = getattr(self, 'sea_ling_use', 0) + 1
            self.ling_n = getattr(self, 'ling_n', 0) + 1
            self.say("\u7075\u5149 \u5f00")
        else:
            self.ling_on = False
            self.say("\u7075\u5149 \u5173")

    def ling_burst(self):
        return


    def sort_bag(self):
        self.bag.sort(key=lambda it: (-self.score(it), -it['q'], -it['lv']))
        self.reset_bag_panels()
        self.refresh_bag_panels()
        self.save_game()

    def toggle_bag(self):
        if not self.bag_open and self.eq_open:
            self.eq_open = False
            self.cv.delete('eqp')
        self.bag_open = not self.bag_open
        if self.bag_open and not hasattr(self, 'st'):
            self.refresh_stats()
        self.draw_bag()

    def appr_scroll(self, dv):
        vis = 10
        self.appr_off = max(0, min(max(0, len(self.bag) - vis), getattr(self, 'appr_off', 0) + int(dv)))
        if self.show_appr:
            self.draw_appraise()

    def synth_scroll(self, dv):
        vis = 12
        self.synth_off = max(0, min(max(0, len(self.bag) - vis), getattr(self, 'synth_off', 0) + int(dv)))
        if self.show_synth:
            self.draw_synth()

    def bag_scroll(self, dv):
        self.bag_off = max(0, min(max(0, len(self.bag) - 12), getattr(self, 'bag_off', 0) + int(dv)))
        if self.bag_open:
            self.draw_bag()


    def bag_detail_open(self, i):
        if i >= len(self.bag) or getattr(self, 'bag_detail_i', None) is not None:
            return
        self.bag_detail_i = i
        self.draw_bag()

    def bag_detail_close(self):
        self.bag_detail_i = None
        self.draw_bag()

    def bag_detail_wear(self, i):
        self.equip_from_bag(i)

    def draw_bag(self):
        c = self.cv
        c.delete('bagp')
        if not self.bag_open:
            return
        x0, y0, w, h = W / 2 - 300, 112, 600, 470
        c.create_rectangle(x0, y0, x0 + w, y0 + h, fill='#0e0c09', outline='#8a6b34',
                           width=2, tags=('bagp',))
        c.create_text(x0 + 18, y0 + 26, text="\u80cc \u5305", fill=GOLD, anchor='w',
                      font=(F, 15, 'bold'), tags=('bagp',))
        c.create_text(x0 + w - 18, y0 + 26, text="E / ESC \u5173\u95ed", fill=DIM, anchor='e',
                      font=(F, 10), tags=('bagp',))
        c.create_rectangle(x0 + w - 132, y0 + 62, x0 + w - 12, y0 + 82, fill='#2e2412',
                           outline='#a8863c', tags=('bagp', 'bgsort'))
        c.create_text(x0 + w - 72, y0 + 72, text="\u8bc4\u5206\u6392\u5e8f", fill='#f0d890',
                      font=(F, 10, 'bold'), tags=('bagp', 'bgsort'))
        c.tag_bind('bgsort', '<Button-1>', lambda e: self.sort_bag())
        _unid = sum(1 for _it in self.bag if not _it.get('app', False))
        c.create_text(x0 + 18, y0 + 52, text="\u6218\u529b %s\u3000\u4e39\u5143 %s\u3000%d/%d \u4ef6\u3000\u672a\u9274 %d"
                                           % (fmtn(self.power()), fmtn(self.yuan),
                                              len(self.bag), BAG_CAP, _unid),
                      fill='#d8c68a', anchor='w', font=(F, 11), tags=('bagp',))
        _pill_total = sum(self.inv.values())
        c.create_text(x0 + 18, y0 + 82, text="\u4e39\u836f %s/%s" % (fmtn(_pill_total), fmtn(PILL_CAP)),
                      fill='#d0a878', anchor='w', font=(F, 11, 'bold'), tags=('bagp',))
        _base = ("\u5f15\u6c14\u4e39", "\u805a\u6c14\u4e39", "\u51dd\u5143\u4e39", "\u6d17\u9ad3\u4e39", "\u7834\u5883\u4e39", "\u6dec\u4f53\u4e39")
        _all = [n for n in PILLS if self.inv.get(n)
                and n not in ("\u500d\u7387\u4e39", "\u9020\u5316\u4e39", "\u6df7\u5143\u4e39", SHEN_PILL)]
        _all.sort(key=lambda n: (n in _base, -self.inv.get(n, 0)))
        names = _all[:9]
        _more = len(_all) - len(names)
        _txt = "\u3000".join("%s\u00d7%d" % (n, self.inv[n]) for n in names) or "\uff08\u7a7a\uff09"
        if _more > 0:
            _txt += "\u3000\u53e6%d\u79cd" % _more
        c.create_text(x0 + 66, y0 + 82, text=_txt, fill=INK, anchor='w', font=(F, 10),
                      tags=('bagp', 'bagpills'))
        c.tag_bind('bagpills', '<Button-3>',
                   lambda e, _l=list(names): self.drop_pill(_l[0], 1) if _l else None)
        c.create_text(x0 + 18, y0 + 106, text="\u6c38\u4e45\u4e39", fill='#7be0d8', anchor='w',
                      font=(F, 10, 'bold'), tags=('bagp',))
        for _j, _pn in enumerate(("\u500d\u7387\u4e39", "\u9020\u5316\u4e39", "\u6df7\u5143\u4e39", SHEN_PILL)):
            _bx = x0 + 70 + _j * 128
            _has = self.inv.get(_pn, 0)
            _bid = 'bgp%d' % _j
            c.create_rectangle(_bx, y0 + 96, _bx + 120, y0 + 118,
                               fill='#14201e' if _has else '#12100c',
                               outline=('#3a7a70' if _has else '#2a2620'), tags=('bagp', _bid))
            c.create_text(_bx + 8, y0 + 107, text="%s\u00d7%d" % (_pn, _has), anchor='w',
                          fill=('#7be0d8' if _has else '#6a6458'), font=(F, 9), tags=('bagp', _bid))
            c.create_text(_bx + 112, y0 + 107, text=("\u670d/\u53f3\u4e22" if _has else "\u65e0"), anchor='e',
                          fill=('#e8d08a' if _has else '#4a453c'), font=(F, 9, 'bold'),
                          tags=('bagp', _bid))
            if _has:
                c.tag_bind(_bid, '<Button-1>', lambda e, _n=_pn: self.use_one(_n))
                c.tag_bind(_bid, '<Button-3>', lambda e, _n=_pn: self.drop_pill(_n, 1))
        c.create_text(x0 + 18, y0 + 136, text="\u88c5\u5907\uff08\u70b9\u51fb\u4f69\u6234\uff09", fill='#d0a878', anchor='w',
                      font=(F, 11, 'bold'), tags=('bagp',))
        _vis = 12
        _off = max(0, min(max(0, len(self.bag) - _vis), getattr(self, 'bag_off', 0)))
        self.bag_off = _off
        _eq_score = [self.score(_x) if _x else -1 for _x in self.equip]
        for vi in range(_vis):
            i = _off + vi
            col = vi % 2
            row = vi // 2
            xx = x0 + 18 + col * 288
            yy = y0 + 154 + row * 50
            rid = 'bgr%d' % i
            has = i < len(self.bag)
            c.create_rectangle(xx, yy, xx + 272, yy + 42,
                               fill='#17140f' if has else '#12100c',
                               outline='#3a2e1a', tags=('bagp', rid))
            if not has:
                continue
            it = self.bag[i]
            if not it.get('app', False):
                c.create_text(xx + 10, yy + 21, text="%s\u672a\u9274\u5b9a \u00b7 %s" % (QUAL[it['q']][0], EQUIP_N[it['slot']]),
                              fill=QUAL[it['q']][1], anchor='w', font=(F, 9), tags=('bagp', rid))
                c.create_text(xx + 216, yy + 21, text="\u9274\u5b9a\u53f0",
                              fill='#8a8070', anchor='e', font=(F, 9, 'bold'), tags=('bagp', rid))
                c.tag_bind(rid, '<Button-1>', lambda e, k=i: self.bag_detail_open(k))
                continue
            c.tag_bind(rid, '<Button-1>', lambda e, i=i: self.bag_detail_open(i))
            c.tag_bind(rid, '<Button-3>', lambda e, i=i: self.equip_from_bag(i))
            _base, _rank, _bs = self.score_parts(it)
            _cmp, _gap = self.slot_gap(it, _bs, _eq_score[it['slot']])
            if _cmp == "\u7a7a":
                _cmp_col = DIM
            elif _cmp == "\u80dc":
                _cmp_col = '#9ad0a0'
            elif _cmp == "\u900a":
                _cmp_col = '#e08a8a'
            else:
                _cmp_col = GOLD
            _cmp_txt = _cmp if _gap == 0 else "%s%+d" % (_cmp, _gap)
            c.create_text(xx + 216, yy + 21, text=_cmp_txt, fill=_cmp_col, anchor='e',
                          font=(F, 10, 'bold'), tags=('bagp', rid))
            c.create_text(xx + 10, yy + 21,
                          text="%s\u00b7%s +%d" % (QUAL[it['q']][0], EQUIP_N[it['slot']],
                                                          it['lv']),
                          fill=QUAL[it['q']][1], anchor='w', font=(F, 9),
                          tags=('bagp', rid))
        c.create_text(x0 + 18, y0 + h - 16, text="\u70b9\u51fb\u88c5\u5907\u67e5\u770b\u8be6\u60c5\uff1b\u53f3\u952e\u4f69\u6234\uff1b\u672a\u9274\u5b9a\u88c5\u5907\u8bf7\u5230 Y \u9274\u5b9a\u53f0\u5904\u7406\uff1b\u80cc\u5305\u5185\u6309\u4e24\u6b21 I \u9500\u6bc1\u5168\u90e8\u88c5\u5907\uff08\u56de\u6536\u4e39\u5143\uff09",
                      fill='#6e6a62', anchor='w', font=(F, 10), tags=('bagp',))
        di = getattr(self, 'bag_detail_i', None)
        if di is not None and not (0 <= di < len(self.bag)):
            di = None
            self.bag_detail_i = None
        if di is not None:
            it = self.bag[di]
            mx0, my0, mw, mh = W / 2 - 210, 168, 420, 286
            c.create_rectangle(mx0, my0, mx0 + mw, my0 + mh, fill='#100d09',
                               outline='#c8a452', width=2, tags=('bagp', 'bagdetail'))
            c.create_text(mx0 + 16, my0 + 22, text="\u88c5\u5907\u8be6\u60c5", fill=GOLD, anchor='w',
                          font=(F, 13, 'bold'), tags=('bagp', 'bagdetail'))
            c.create_rectangle(mx0 + mw - 64, my0 + 12, mx0 + mw - 16, my0 + 36,
                               fill='#2a2016', outline='#6a5230', tags=('bagp', 'bagdetail', 'bagdetail_close'))
            c.create_text(mx0 + mw - 40, my0 + 24, text="\u5173\u95ed", fill='#e8d08a',
                          anchor='center', font=(F, 10, 'bold'), tags=('bagp', 'bagdetail', 'bagdetail_close'))
            c.tag_bind('bagdetail_close', '<Button-1>', lambda e: self.bag_detail_close())
            _done = it.get('app', False)
            _lvm = (1 + it['lv'] * 0.06) * (1 + it.get('rt', 0) * 0.18)
            c.create_text(mx0 + 16, my0 + 52,
                          text="%s\u00b7%s +%d\u9636%s" % (QUAL[it['q']][0], EQUIP_N[it['slot']], it['lv'],
                                  ROMAN[int(it.get('rt', 0)) - 1] if it.get('rt', 0) else '-'),
                          fill=QUAL[it['q']][1], anchor='w', font=(F, 11, 'bold'), tags=('bagp', 'bagdetail'))
            if _done:
                _base, _rank, _total = self.score_parts(it)
                _cmp, _gap = self.slot_gap(it, _total, _eq_score[it['slot']])
                c.create_text(mx0 + 16, my0 + 78,
                              text="\u653b %d\u3000\u9632 %d\u3000\u8840 %s" % (int(it['atk'] * _lvm), int(it['df'] * _lvm), fmtn(int(it['hp'] * _lvm))),
                              fill='#e0d8c4', anchor='w', font=(F, 10), tags=('bagp', 'bagdetail'))
                c.create_text(mx0 + 16, my0 + 100,
                              text="\u66b4 %.1f%%\u3000\u5438 %.1f%%\u3000\u4f24 %.1f%%" % (it['crit'] * 100, it['drain'] * 100, it['dmg'] * 100),
                              fill='#c8c2b2', anchor='w', font=(F, 10), tags=('bagp', 'bagdetail'))
                c.create_text(mx0 + 16, my0 + 122,
                              text="\u8bc4\u5206 %s\uff08\u57fa\u7840%s \u8bcd\u6761%s\uff09\u3000%s\u3000\u5bf9\u6bd4 %s%+d"
                                   % (fmtn(_total), fmtn(_base), fmtn(_rank), self.eq_comment(it), _cmp, _gap),
                              fill='#d0a878', anchor='w', font=(F, 10, 'bold'), tags=('bagp', 'bagdetail'))
                _af = it.get('af') or []
                _afg = it.get('afg') or []
                _afv = it.get('afv') or []
                if not _af:
                    c.create_text(mx0 + 16, my0 + 150, text="\u65e0\u8bcd\u6761", fill='#9ad0a0',
                                  anchor='w', font=(F, 10), tags=('bagp', 'bagdetail'))
                for _k2, _an in enumerate(_af[:5]):
                    _yy = my0 + 150 + _k2 * 24
                    _gr = _afg[_k2] if _k2 < len(_afg) else 1
                    _tv = _afv[_k2] if _k2 < len(_afv) else ''
                    _kd = AFFIX_NAME.get(_an, 'atk')
                    _kdn = AFFIX_KD.get(_kd, "\u653b\u51fb")
                    c.create_text(mx0 + 16, _yy,
                                  text="%s %s +%s\u3000%s" % (ROMAN[_gr - 1], _an, _tv, _kdn),
                                  fill='#9ad0a0', anchor='w', font=(F, 10), tags=('bagp', 'bagdetail'))
                c.create_rectangle(mx0 + mw - 150, my0 + mh - 42, mx0 + mw - 16, my0 + mh - 12,
                                   fill='#2e2412', outline='#a8863c', tags=('bagp', 'bagdetail', 'bagdetail_wear'))
                c.create_text(mx0 + mw - 83, my0 + mh - 27, text="\u4f69\u6234", fill='#f0d890',
                              anchor='center', font=(F, 10, 'bold'), tags=('bagp', 'bagdetail', 'bagdetail_wear'))
                c.tag_bind('bagdetail_wear', '<Button-1>', lambda e, k=di: self.bag_detail_wear(k))
            else:
                c.create_text(mx0 + 16, my0 + 78, text="\u57fa\u7840 \u653b %d\u3000\u9632 %d\u3000\u8840 %s" % (it['atk'], it['df'], fmtn(it['hp'])),
                              fill='#e0d8c4', anchor='w', font=(F, 10), tags=('bagp', 'bagdetail'))
                c.create_text(mx0 + 16, my0 + 100, text="\u66b4 %.1f%%\u3000\u5438 %.1f%%\u3000\u4f24 %.1f%%" % (it['crit'] * 100, it['drain'] * 100, it['dmg'] * 100),
                              fill='#c8c2b2', anchor='w', font=(F, 10), tags=('bagp', 'bagdetail'))
                c.create_text(mx0 + 16, my0 + 122, text="\u672a\u9274\u5b9a\uff1a\u8bcd\u6761\u4e0e\u8bc4\u5206\u9690\u85cf\uff1b\u9884\u8ba1\u9274\u5b9a\u9700 %d \u4e39\u5143" % self.app_cost(it), fill='#8a8070',
                              anchor='w', font=(F, 10), tags=('bagp', 'bagdetail'))
        c.tag_raise('bagp')

    def app_cost(self, it):
        return 6 + it['q'] * 10 + self.mtier() * 2

    def bag_locked_appraise(self, i):
        self.say("\u80cc\u5305\u5185\u4e0d\u53ef\u9274\u5b9a\uff0c\u8bf7\u5230 Y \u9274\u5b9a\u53f0\u5904\u7406")

    def roll_affix(self, it, cnt=None):
        af = it.setdefault('af', [])
        it['afg'] = it.get('afg') or []
        it['afv'] = it.get('afv') or []
        used = set(af)
        pool = [a for a in AFFIX if a[0] not in used]
        if cnt is None:
            cnt = 1 if it['q'] < 2 else (2 if it['q'] < 4 else 3)
            if random.random() < 0.25:
                cnt += 1
        cnt = max(0, min(int(cnt), affix_cap(it['q']) - len(af)))
        sc = (1 + self.mtier() * 0.55) * (1 + it['q'] * 0.22) * (1 + it['lv'] * 0.08)
        got = []
        for _ in range(cnt):
            if not pool:
                break
            a = random.choice(pool)
            pool.remove(a)
            lo, hi = a[2], a[3]
            raw = random.uniform(lo, hi)
            v = raw * sc
            frac = 0.5 if hi <= lo else min(1.0, max(0.0, (raw - lo) / (hi - lo)))
            gr = min(5, max(1, int(frac * 5) + 1))
            if a[1] in ('crit', 'drain', 'dmg'):
                it[a[1]] = round(it[a[1]] + v, 3)
                tv = '%.1f%%' % (v * 100)
                got.append('%s %s +%s' % (ROMAN[gr - 1], a[0], tv))
            elif a[1] == 'hp':
                iv = max(1, int(v * 8))
                it['hp'] += iv
                tv = fmtn(iv)
                got.append('%s %s +%s' % (ROMAN[gr - 1], a[0], tv))
            else:
                iv = max(1, int(v))
                it[a[1]] += iv
                tv = '%d' % iv
                got.append('%s %s +%s' % (ROMAN[gr - 1], a[0], tv))
            af.append(a[0])
            it['afg'].append(gr)
            it['afv'].append(tv)
        return got

    def identify(self, i, bulk=False):
        if i >= len(self.bag):
            return
        it = self.bag[i]
        if it.get('app', False):
            if not bulk:
                self.say("\u8be5\u88c5\u5907\u5df2\u9274\u5b9a")
            return
        cost = self.app_cost(it)
        if self.yuan < cost:
            if not bulk:
                self.say("\u9274\u5b9d\u9700 %d \u4e39\u5143\uff0c\u4e39\u5143\u4e0d\u8db3" % cost)
            return
        self.yuan -= cost
        it['app'] = True
        self.appr_result = None if bulk else i
        self.appr_reveal = 0
        self.ident_n += 1
        up = ''
        if it['q'] < len(QUAL) - 1 and random.random() < 0.12:
            it['q'] += 1
            self.shine_n += 1
            for k in ('atk', 'df', 'hp'):
                it[k] = int(it[k] * 1.18)
            for k in ('crit', 'drain', 'dmg'):
                it[k] = round(it[k] * 1.18, 3)
            up += "\uff0c\u5b9d\u5149\u51b2\u9876\uff0c\u54c1\u8d28\u5347\u4e3a\u300c%s\u300d" % QUAL[it['q']][0]
        got = self.roll_affix(it)
        if got:
            up += "\uff0c\u8bcd\u6761\uff1a" + "\u3001".join(got)
        if not bulk:
            self.say("\u9274\u5b9a %s\u00b7%s\uff0c\u8017 %d \u4e39\u5143%s"
                     % (QUAL[it['q']][0], EQUIP_N[it['slot']], cost, up))
        self.draw_bag()
        if not bulk:
            self.save_game()
            self.schedule_appr_reveal()
        if getattr(self, 'show_appr', False):
            self.draw_appraise()

    def appraise_result_close(self):
        self.cancel_appr_timer()
        self.appr_result = None
        self.appr_reveal = 0
        self.appr_summary = None
        self.draw_appraise()

    def cancel_appr_timer(self):
        t = getattr(self, 'appr_timer', None)
        if t is not None:
            try:
                self.root.after_cancel(t)
            except Exception:
                pass
        self.appr_timer = None

    def schedule_appr_reveal(self):
        self.cancel_appr_timer()
        self.appr_timer = self.root.after(180, self.appr_reveal_step)

    def appr_reveal_step(self):
        self.appr_timer = None
        if not getattr(self, 'show_appr', False):
            return
        ri = getattr(self, 'appr_result', None)
        if ri is None or not (0 <= ri < len(self.bag)):
            return
        n = len(self.bag[ri].get('af') or [])
        if self.appr_reveal < n + 1:
            self.appr_reveal += 1
            self.draw_appraise()
            if self.appr_reveal <= n + 1:
                self.schedule_appr_reveal()

    def appraise_all(self):
        n = 0
        spent = 0
        best = None
        comments = {}
        for i, it in enumerate(self.bag[:]):
            if it.get('app', False):
                continue
            cost = self.app_cost(it)
            if self.yuan < cost:
                continue
            self.identify(i, True)
            n += 1
            spent += cost
            lab = self.eq_comment(it)
            comments[lab] = comments.get(lab, 0) + 1
            if best is None or self.score(it) > self.score(best):
                best = it
        if n:
            self.appr_summary = {'n': n, 'cost': spent, 'best': best, 'comments': comments}
            self.save_game()
            self.say("\u4e00\u952e\u9274\u5b9a\u5b8c\u6210 %d \u4ef6" % n)
        else:
            self.appr_summary = None
            self.say("\u6ca1\u6709\u53ef\u9274\u5b9a\u88c5\u5907\u6216\u4e39\u5143\u4e0d\u8db3")
        self.draw_appraise()

    def equip_from_bag(self, i):
        if i >= len(self.bag):
            return
        if not self.bag[i].get('app', False):
            self.say("\u5148\u9274\u5b9a\u624d\u80fd\u4f69\u6234")
            return
        it = self.bag.pop(i)
        old = self.equip[it['slot']]
        self.equip[it['slot']] = it
        if old:
            self.bag.append(old)
        self.say("\u4f69\u6234 %s\u00b7%s +%d" % (QUAL[it['q']][0], EQUIP_N[it['slot']], it['lv']))
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        self.reset_bag_panels()
        self.refresh_bag_panels()
        self.save_game()

    def toggle_eq(self):
        if not self.eq_open and self.bag_open:
            self.bag_open = False
            self.cv.delete('bagp')
        self.eq_open = not self.eq_open
        if not hasattr(self, 'st'):
            self.refresh_stats()
        self.draw_eq()

    def draw_eq(self):
        c = self.cv
        c.delete('eqp')
        if not self.eq_open:
            return
        x0, y0, w, h = W / 2 - 285, 112, 570, 452
        c.create_rectangle(x0, y0, x0 + w, y0 + h, fill='#0e0c09', outline='#8a6b34',
                           width=2, tags=('eqp',))
        c.create_text(x0 + 18, y0 + 26, text="\u88c5 \u5907 \u00b7 \u6218 \u529b", fill=GOLD, anchor='w',
                      font=(F, 15, 'bold'), tags=('eqp',))
        c.create_text(x0 + w - 18, y0 + 26, text="T / ESC \u5173\u95ed", fill=DIM, anchor='e',
                      font=(F, 10), tags=('eqp',))
        _cnt = {}
        _enh = 0
        _asc = 0
        for _it in self.equip:
            if _it:
                _cnt[_it['q']] = _cnt.get(_it['q'], 0) + 1
                _enh += _it['lv']
                _asc += int(_it.get('rt', 0))
        _sq = max(_cnt, key=lambda k: _cnt[k]) if _cnt else -1
        _sn = _cnt.get(_sq, 0)
        if _sn >= 2:
            _set_txt = "%s x%d" % (QUAL[_sq][0], _sn)
        elif _sn:
            _set_txt = "%s x%d\u3000%s" % (QUAL[_sq][0], _sn, '\u540c2\u4ef6\u8fbe\u6210\u52a0\u6210')
        else:
            _set_txt = "\u65e0"
        c.create_text(x0 + 18, y0 + 54,
                      text="\u6218\u529b %s\u3000\u4e39\u5143 %s\u3000\u5957\u88c5 %s\u3000\u5f3a\u5316 +%d/%d\u3000\u5347\u9636 +%d/%d"
                           % (fmtn(self.power()), fmtn(self.yuan),
                              ('+%d%%\u3000%s' % (int(self.sb * 100), _set_txt)) if self.sb else _set_txt,
                              _enh, ENH_CAP * 6, _asc, ASC_CAP * 6),
                      fill='#d8c68a', anchor='w', font=(F, 11), tags=('eqp',))
        for i in range(6):
            it = self.equip[i]
            yy = y0 + 76 + i * 46
            rid = 'eqr%d' % i
            c.create_rectangle(x0 + 16, yy, x0 + w - 16, yy + 40, fill='#17140f',
                               outline='#3a2e1a', tags=('eqp', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, i=i: self.enh(i))
            c.tag_bind(rid, '<Button-3>', lambda e, i=i: self.asc(i))
            if it is None:
                c.create_text(x0 + 28, yy + 20, text=SLOTN[i] + "\u3000\u2014\u2014 \u672a\u88c5\u5907", fill='#5e5a54',
                              anchor='w', font=(F, 11), tags=('eqp', rid))
                continue
            lvm = (1 + it['lv'] * 0.06) * (1 + it.get('rt', 0) * 0.18)
            parts = []
            if it['atk']:
                parts.append("\u653b %d" % int(it['atk'] * lvm))
            if it['df']:
                parts.append("\u9632 %d" % int(it['df'] * lvm))
            if it['hp']:
                parts.append("\u8840 %d" % int(it['hp'] * lvm))
            if it['crit']:
                parts.append("\u66b4 %d%%" % round(it['crit'] * 100))
            if it['drain']:
                parts.append("\u5438 %d%%" % round(it['drain'] * 100))
            if it['dmg']:
                parts.append("\u4f24 %d%%" % round(it['dmg'] * 100))
            c.create_text(x0 + 28, yy + 20,
                          text="%s\u3000%s\u00b7%s +%d\u9636%s\u3000%s\u3000[%s]"
                               % (SLOTN[i], QUAL[it['q']][0], EQUIP_N[i], it['lv'],
                                  ROMAN[int(it.get('rt', 0)) - 1] if it.get('rt', 0) else '-',
                                  "\u3000".join(parts), self.eq_comment(it)),
                          fill=QUAL[it['q']][1], anchor='w', font=(F, 10), tags=('eqp', rid))
            _cost, _aq, _an = self.asc_cost(it)
            _enh_txt = "\u5f3a\u5316\u6ee1" if it['lv'] >= ENH_CAP else "\u5f3a -%d" % (6 + it['lv'] * 4)
            _asc_txt = "\u9636\u6ee1" if int(it.get('rt', 0)) >= ASC_CAP else "\u9636\u5143%d \u805a%d\u51dd%d" % (_cost, _aq, _an)
            c.create_text(x0 + w - 30, yy + 11, text=_enh_txt, fill=DIM, anchor='e', font=(F, 9), tags=('eqp', rid))
            c.create_text(x0 + w - 30, yy + 29, text=_asc_txt, fill='#b9a672', anchor='e', font=(F, 9), tags=('eqp', rid))
        c.create_text(x0 + 18, y0 + h - 18, text="\u5de6\u952e\u5f3a\u5316\uff08+%d \u4e0a\u9650\uff09\u3001\u53f3\u952e\u5347\u9636\uff08%d \u9636\u4e0a\u9650\uff09" % (ENH_CAP, ASC_CAP),
                      fill='#6e6a62', anchor='w', font=(F, 10), tags=('eqp',))
        c.create_rectangle(x0 + w - 396, y0 + h - 40, x0 + w - 284, y0 + h - 8,
                           fill='#2a2016', outline='#6a5230', tags=('eqp', 'eqclear'))
        c.create_text(x0 + w - 340, y0 + h - 24, text="\u4e00\u952e\u5378\u4e0b", fill='#e8d08a',
                      font=(F, 10, 'bold'), tags=('eqp', 'eqclear'))
        c.tag_bind('eqclear', '<Button-1>', lambda e: self.unequip_all())
        c.create_rectangle(x0 + w - 264, y0 + h - 40, x0 + w - 148, y0 + h - 8,
                           fill='#2a2016', outline='#6a5230', tags=('eqp', 'eqwear'))
        c.create_text(x0 + w - 206, y0 + h - 24, text="\u4e00\u952e\u7a7f\u642d", fill='#e8d08a',
                      font=(F, 10, 'bold'), tags=('eqp', 'eqwear'))
        c.tag_bind('eqwear', '<Button-1>', lambda e: self.auto_equip())
        c.create_rectangle(x0 + w - 132, y0 + h - 40, x0 + w - 16, y0 + h - 8,
                           fill='#2a2016', outline='#6a5230', tags=('eqp', 'eqall'))
        c.create_text(x0 + w - 74, y0 + h - 24, text="\u4e00\u952e\u5f3a\u5316", fill='#e8d08a',
                      font=(F, 10, 'bold'), tags=('eqp', 'eqall'))
        c.tag_bind('eqall', '<Button-1>', lambda e: self.enh_all())
        c.tag_raise('eqp')

    def unequip_all(self):
        n = 0
        for i, it in enumerate(self.equip):
            if not it:
                continue
            if len(self.bag) >= BAG_CAP:
                self.say("\u80cc\u5305\u5df2\u6ee1\uff0c\u65e0\u6cd5\u7ee7\u7eed\u5378\u4e0b\u88c5\u5907")
                break
            self.bag.append(it)
            self.equip[i] = None
            n += 1
        if n:
            self.refresh_stats()
            self.hp = min(self.hp, self.maxhp)
            self.reset_bag_panels()
            self.refresh_bag_panels()
            self.save_game()
            self.toast("\u4e00\u952e\u5378\u4e0b", "\u5378\u4e0b %d \u4ef6" % n, "\u5df2\u56de\u5230\u80cc\u5305")
            self.say("\u4e00\u952e\u5378\u4e0b\uff1a%d \u4ef6\u88c5\u5907\u56de\u5230\u80cc\u5305" % n)
        self.draw_eq()
        self.draw_bag()

    def auto_equip(self):
        n = 0
        for slot in range(6):
            cur = self.equip[slot]
            best = cur
            bi = None
            bq = cur['q'] if cur else -1
            ba = len(cur.get('af') or []) if cur else 0
            bs = self.score(cur) if cur else -1
            for i, it in enumerate(self.bag):
                if it['slot'] != slot or not it.get('app', False):
                    continue
                kq = it['q']
                ka = len(it.get('af') or [])
                ks = self.score(it)
                if (kq, ka, ks) > (bq, ba, bs):
                    best, bi, bq, ba, bs = it, i, kq, ka, ks
            if bi is not None and best is not cur:
                old = self.bag.pop(bi)
                oldcur = self.equip[slot]
                self.equip[slot] = old
                if oldcur:
                    self.bag.append(oldcur)
                n += 1
        if n:
            self.refresh_stats()
            self.hp = min(self.hp, self.maxhp)
            self.reset_bag_panels()
            self.refresh_bag_panels()
            self.save_game()
            self.toast("\u4e00\u952e\u7a7f\u642d", "\u66f4\u6362 %d \u4ef6" % n, "\u6309\u54c1\u8d28\u4e0e\u8bcd\u6761\u62e9\u4f18")
            self.say("\u4e00\u952e\u7a7f\u642d\uff1a\u66f4\u6362 %d \u4ef6" % n)
        else:
            self.say("\u5f53\u524d\u88c5\u5907\u5df2\u662f\u5404\u90e8\u4f4d\u6700\u4f73")
        self.draw_eq()
        self.draw_bag()

    def enh_all(self):
        n = 0
        spent = 0
        for _r in range(ENH_CAP * 6):
            cand = None
            for i, it in enumerate(self.equip):
                if it and it['lv'] < ENH_CAP and (cand is None or it['lv'] < self.equip[cand]['lv']):
                    cand = i
            if cand is None:
                break
            it = self.equip[cand]
            cost = 6 + it['lv'] * 4
            if self.yuan < cost:
                break
            self.yuan -= cost
            spent += cost
            it['lv'] += 1
            n += 1
        if not n:
            self.say("\u4e00\u952e\u5f3a\u5316\uff1a\u4e39\u5143\u4e0d\u8db3\u6216\u5168\u8eab\u5df2 +%d" % ENH_CAP)
        else:
            self.refresh_stats()
            self.hp = min(self.hp, self.maxhp)
            self.refresh_bag_panels()
            self.save_game()
            self.toast("\u4e00 \u952e \u5f3a \u5316", "\u5171 +%d \u7ea7" % n, "\u8017\u4e39\u5143 %s" % fmtn(spent))
            self.say("\u4e00\u952e\u5f3a\u5316\uff1a%d \u7ea7\u3000\u8017\u4e39\u5143 %s" % (n, fmtn(spent)))
        self.draw_eq()

    def enh(self, i):
        it = self.equip[i]
        if not it:
            self.say("%s \u8fd8\u6ca1\u88c5\u5907" % SLOTN[i])
            return
        if it['lv'] >= ENH_CAP:
            self.say("%s \u5df2\u5f3a\u5316\u81f3 +%d" % (SLOTN[i], ENH_CAP))
            return
        cost = 6 + it['lv'] * 4
        if self.yuan < cost:
            self.say("\u4e39\u5143\u4e0d\u8db3\uff0c\u5f3a\u5316 %s \u9700 %d" % (SLOTN[i], cost))
            return
        self.yuan -= cost
        it['lv'] += 1
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        self.refresh_bag_panels()
        self.save_game()
        self.say("%s \u5f3a\u5316\u81f3 +%d" % (SLOTN[i], it['lv']))
        self.draw_eq()

    def asc_cost(self, it):
        rt = int(it.get('rt', 0))
        return 30 + rt * 25 + it['q'] * 8, 2 + rt * 2, 1 + rt

    def asc(self, i):
        it = self.equip[i]
        if not it:
            self.say("%s \u8fd8\u6ca1\u88c5\u5907" % SLOTN[i])
            return
        rt = int(it.get('rt', 0))
        if rt >= ASC_CAP:
            self.say("%s \u5df2\u5347\u9636\u81f3\u9636%d" % (SLOTN[i], ASC_CAP))
            return
        cost, need_q, need_n = self.asc_cost(it)
        if self.yuan < cost:
            self.say("\u4e39\u5143\u4e0d\u8db3\uff0c\u5347\u9636 %s \u9700 %d" % (SLOTN[i], cost))
            return
        qnm = "\u805a\u6c14\u4e39"
        nnm = "\u51dd\u5143\u4e39"
        if self.inv.get(qnm, 0) < need_q or self.inv.get(nnm, 0) < need_n:
            self.say("\u6750\u6599\u4e0d\u8db3\uff1a%s\u00d7%d\u3001%s\u00d7%d" % (qnm, need_q, nnm, need_n))
            return
        self.yuan -= cost
        for nm, need in ((qnm, need_q), (nnm, need_n)):
            self.inv[nm] -= need
            if self.inv[nm] <= 0:
                self.inv.pop(nm, None)
        it['rt'] = rt + 1
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        self.refresh_bag_panels()
        self.save_game()
        self.say("%s \u5347\u9636\u81f3\u9636%d\uff0c\u4fdd\u7559 +%d \u5f3a\u5316" % (SLOTN[i], it['rt'], it['lv']))
        self.draw_eq()

    def toggle_map(self):
        self.show_map = not self.show_map
        c = self.cv
        c.delete('map')
        if not self.show_map:
            return
        x0, y0, mw, mh = 228, 112, 656, 547
        self.mx0, self.my0, self.mw, self.mh = x0, y0, mw, mh
        self.msc = mw / WORLD_W
        c.create_rectangle(x0 - 8, y0 - 34, x0 + mw + 8, y0 + mh + 8, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('map',))
        c.create_text(x0, y0 - 18, text="\u4e39\u3000\u56fe", fill=GOLD, anchor='w',
                      font=(F, 12, 'bold'), tags=('map',))
        c.create_text(x0 + mw, y0 - 18, text="M \u5173\u95ed", fill=DIM, anchor='e',
                      font=(F, 10), tags=('map',))
        for i in range(1, 6):
            gx = x0 + mw * i / 6
            c.create_line(gx, y0, gx, y0 + mh, fill='#2a2116', tags=('map',))
        for i in range(1, 5):
            gy = y0 + mh * i / 5
            c.create_line(x0, gy, x0 + mw, gy, fill='#2a2116', tags=('map',))
        self.m_en = [c.create_oval(0, 0, 0, 0, fill='#d96b54', outline='', tags=('map',))
                     for _ in range(24)]
        self.m_dr = [c.create_oval(0, 0, 0, 0, fill='#e8d08a', outline='', tags=('map',))
                     for _ in range(16)]
        self.m_pl = c.create_oval(0, 0, 0, 0, fill='#6cba92', outline=GOLD, width=2, tags=('map',))
        m = MAPS[self.map_i]
        self.m_bld = [c.create_rectangle(0, 0, 0, 0, fill='', outline='#7a6438',
                                         tags=('map',)) for _ in m['build']]
        self.m_pool = c.create_oval(0, 0, 0, 0, outline='#c8a04a', dash=(3, 3), tags=('map',))
        self.m_boss = c.create_oval(0, 0, 0, 0, fill='#d94a3a', outline='#ffd166', width=2,
                                    tags=('map',))
        self.m_bosst = c.create_text(0, 0, text="\u738b", fill='#ffd166', font=(F, 8, 'bold'),
                                     tags=('map',))
        self.m_spr = c.create_oval(0, 0, 0, 0, outline='#b06ae0', dash=(3, 3), tags=('map',))
        self.m_ai = [c.create_oval(0, 0, 0, 0, fill='#e07a4a', outline='', tags=('map',))
                    for _ in range(8)]
        self.m_pg = [c.create_oval(0, 0, 0, 0, fill='#6cbae8', outline='#dff2ff', tags=('map',))
                    for _ in range(6)]
        self.m_sprt = c.create_text(0, 0, text="\u6cc9", fill='#c9a2f0', font=(F, 8, 'bold'),
                                    tags=('map',))
        lst = "\u3000".join('%s%d %s %d' % ("\u2605" if i == self.map_i else '', i + 1,
                                       MAPS[i]['name'], MAPS[i]['req']) for i in range(3))
        c.create_text(x0 + 6, y0 + mh - 44, text=lst, fill='#c8b478', anchor='w',
                      font=(F, 9), tags=('map',))
        self.m_ont = c.create_text(x0 + 6, y0 + mh - 66, text='', fill='#9fd8b4',
                                   anchor='w', font=(F, 9), tags=('map',))
        self.m_ont_txt = None
        c.create_text(x0 + 6, y0 + mh - 22, text="\u7eff \u4f60\u3000\u7ea2 \u5996\u3000\u9ec4 \u6389\u843d\u3000\u6846 \u5efa\u7b51\u3000\u738b BOSS\u3000\u7d2b \u5996\u6c14\u6cc9\u3000\u6a59 \u6563\u4fee\u3000\u84dd \u540c\u4fee",
                      fill=DIM, anchor='w', font=(F, 9), tags=('map',))
        cx, cy = x0 + mw / 2, y0 + mh / 2
        self.update_map()

    def update_map(self):
        c = self.cv
        self.map_online_txt()
        x0, y0 = self.mx0, self.my0
        mw, mh = self.mw, self.mh
        s = min(mw / WORLD_W, mh / WORLD_H)
        ox = x0 + (mw - WORLD_W * s) / 2
        oy = y0 + (mh - WORLD_H * s) / 2

        def put(dot, wx, wy, r):
            dx, dy = ox + wx * s, oy + wy * s
            if x0 < dx < x0 + mw and y0 < dy < y0 + mh:
                c.coords(dot, dx - r, dy - r, dx + r, dy + r)
            else:
                c.coords(dot, -30, -30, -30, -30)

        def bx(v):
            return max(x0, min(x0 + mw, v))

        def by(v):
            return max(y0, min(y0 + mh, v))

        for i, (bxx, byy, bw, bh, nm) in enumerate(MAPS[self.map_i]['build']):
            ax, ay = ox + bxx * s, oy + byy * s
            ex2, ey2 = ox + (bxx + bw) * s, oy + (byy + bh) * s
            if ex2 < x0 or ax > x0 + mw or ey2 < y0 or ay > y0 + mh:
                c.coords(self.m_bld[i], -40, -40, -40, -40)
            else:
                c.coords(self.m_bld[i], bx(ax), by(ay), bx(ex2), by(ey2))
        ppx, ppy = MAPS[self.map_i]['pool']
        c.coords(self.m_pool, bx(ox + (ppx - 170) * s), by(oy + (ppy - 170) * s),
                 bx(ox + (ppx + 170) * s), by(oy + (ppy + 170) * s))
        kx, ky = MAPS[self.map_i]['spawn_pt']
        skx, sky = ox + kx * s, oy + ky * s
        if x0 < skx < x0 + mw and y0 < sky < y0 + mh and self.wv_left > 0:
            c.coords(self.m_spr, skx - 7, sky - 7, skx + 7, sky + 7)
            c.coords(self.m_sprt, skx + 10, sky - 1)
        else:
            c.coords(self.m_spr, -40, -40, -40, -40)
            c.coords(self.m_sprt, -40, -40)
        bs = [e for e in self.enemies if e.get('boss')]
        if bs:
            ex1, ey1 = ox + bs[0]['x'] * s, oy + bs[0]['y'] * s
        if bs and x0 < ex1 < x0 + mw and y0 < ey1 < y0 + mh:
            c.coords(self.m_boss, ex1 - 5, ey1 - 5, ex1 + 5, ey1 + 5)
            c.coords(self.m_bosst, ex1 + 9, ey1 - 6)
        else:
            c.coords(self.m_boss, -40, -40, -40, -40)
            c.coords(self.m_bosst, -40, -40)

        put(self.m_pl, self.px, self.py, 8)
        for i, dot in enumerate(self.m_en):
            if i < len(self.enemies):
                put(dot, self.enemies[i]['x'], self.enemies[i]['y'], 4)
            else:
                c.coords(dot, -30, -30, -30, -30)
        adots = [e for e in self.enemies if e.get('ai') is not None]
        for i, dot in enumerate(self.m_ai):
            if i < len(adots):
                put(dot, adots[i]['x'], adots[i]['y'], 4)
            else:
                c.coords(dot, -30, -30, -30, -30)
        pgs = [(k, v) for k, v in list(getattr(self, 'peers', {}).items())
               if v.get('m') == self.map_i and time.time() - v['t'] < 20][:6]
        for i, dot in enumerate(self.m_pg):
            if i < len(pgs):
                put(dot, pgs[i][1]['x'], pgs[i][1]['y'], 4)
            else:
                c.coords(dot, -30, -30, -30, -30)
        for i, dot in enumerate(self.m_dr):
            if i < len(self.items):
                put(dot, self.items[i]['x'], self.items[i]['y'], 2)
            else:
                c.coords(dot, -30, -30, -30, -30)

    def on_down(self, e):
        self.act_t = 0.0
        k = e.keysym.lower()
        self.keys.add(k)
        ce = getattr(self, 'chat_entry', None)
        if ce is not None:
            try:
                if self.root.focus_get() == ce:
                    return
            except Exception:
                pass
        if getattr(self, 'show_code', False):
            if k == 'return':
                self.code_done()
            elif k == 'escape':
                self.code_close()
            elif k == 'backspace':
                self.code_buf = (getattr(self, 'code_buf', '') or '')[:-1]
                self.draw_code()
            elif len(k) == 1 and k in '0123456789abcdef':
                if len(getattr(self, 'code_buf', '') or '') < 10:
                    self.code_buf = (getattr(self, 'code_buf', '') or '') + k
                    self.draw_code()
            return
        if getattr(self, 'show_name', False):
            if k == 'return':
                self.name_done()
            elif k == 'escape':
                self.name_close()
            elif k == 'backspace':
                self.name_buf = (getattr(self, 'name_buf', '') or '')[:-1]
                self.draw_name()
            elif len(k) == 1 and k.isalnum() and len(k) == 1:
                if len(getattr(self, 'name_buf', '') or '') < 8:
                    self.name_buf = (getattr(self, 'name_buf', '') or '') + k.upper()
                    self.draw_name()
            return
        if getattr(self, 'key_act', None):
            if k != 'escape' and len(k) == 1 and k.isalnum():
                self.set_bind(self.key_act, k)
            self.key_act = None
            self.save_game()
            if getattr(self, 'show_keys', False):
                self.draw_keys()
            return
        if k == 'escape':
            if getattr(self, 'log_open', None) is not None and self.scene == 'log':
                self.log_close()
                return
            if getattr(self, 'chat_open', False):
                self.toggle_chat()
                return
            if getattr(self, 'show_name', False):
                self.name_close()
                return
            if getattr(self, 'show_ev', False):
                self.show_ev = False
                self.draw_events()
                return
            if getattr(self, 'lot_detail_i', -1) >= 0:
                self.lot_detail_close()
                return
            if getattr(self, 'show_lot', False):
                self.toggle_lot()
                return
            if getattr(self, 'show_folio', False):
                self.toggle_folio()
                return
            if getattr(self, 'show_pillf', False):
                self.toggle_pillf()
                return
            if getattr(self, 'show_keys', False):
                self.toggle_keys()
                return
            if self.show_set:
                self.toggle_set()
                return
            if self.show_task:
                self.toggle_task()
                return
            if self.show_char:
                self.toggle_char()
                return
            if getattr(self, 'show_synth', False):
                self.toggle_synth()
                return
            if self.show_appr:
                self.toggle_appraise()
                return
            if getattr(self, 'bag_detail_i', None) is not None:
                self.bag_detail_close()
                return
            if self.bag_open:
                self.toggle_bag()
                return
            if self.eq_open:
                self.toggle_eq()
                return
            if self.show_season:
                self.toggle_season()
                return
            if getattr(self, 'show_rank', False):
                self.toggle_rank()
                return
            if getattr(self, 'show_stat', False):
                self.toggle_stat()
                return
            if getattr(self, 'show_dg', False):
                self.toggle_dgmap()
                return
            if self.show_pet:
                self.toggle_pet()
                return
            if self.scene == 'log':
                self.build_menu()
            elif self.scene == 'play':
                self.build_menu()
            return
        if self.scene != 'play':
            return
        if k == self.kof('map') or k == 'm':
            self.toggle_map()
            return
        if self.show_map:
            return
        if k == self.kof('info') and self.scene == 'play':
            self.toggle_info()
            return
        if k == 'space':
            self.paused = not self.paused
            self.say("\u5df2\u6682\u505c\u3000\u7a7a\u683c\u7ee7\u7eed" if self.paused else "\u7ee7\u7eed")
            return
        if k in ('w', 'a', 's', 'd', 'up', 'down', 'left', 'right') and self.idle:
            self.idle = False
            self.say("\u9000\u51fa\u6302\u673a")
        if k == self.kof('pickup'):
            if self.pickup_near(180):
                return
            if self.ai_trade():
                return
            self.bld_act()
            return
        if k == self.kof('bag'):
            self.toggle_bag()
            return
        if k == self.kof('eatall'):
            self.eat_all()
            return
        if k == self.kof('idle'):
            self.toggle_idle()
            return
        if k == self.kof('info'):
            self.toggle_info()
            return
        if k == self.kof('task'):
            self.toggle_task()
            return
        if k == self.kof('folio'):
            self.toggle_folio()
            return
        if k == self.kof('pillf'):
            self.toggle_pillf()
            return
        if k == self.kof('char'):
            self.toggle_char()
            return
        if k == self.kof('appr'):
            self.toggle_appraise()
            return
        if k == self.kof('eq'):
            self.toggle_eq()
            return
        if k == self.kof('season'):
            self.toggle_season()
            return
        if k == self.kof('stat'):
            self.toggle_stat()
            return
        if k == self.kof('pet'):
            self.toggle_pet()
            return
        if k == self.kof('dg'):
            self.cmd_dg()
            return
        if k == self.kof('tw'):
            self.cmd_tw()
            return
        if k == 'i' and self.bag_open:
            self.wipe_bag()
            return
        if self.eq_open or self.bag_open:
            return
        if k == self.kof('eatq'):
            for n in ("\u51dd\u5143\u4e39", "\u805a\u6c14\u4e39", "\u5f15\u6c14\u4e39"):
                if self.inv.get(n):
                    self.eat(n)
                    break

    def on_up(self, e):
        self.keys.discard(e.keysym.lower())

    def fit_cv(self):
        sc = self.sc
        if sc > 0.999:
            return
        cv = self.cv
        for nm in ('create_line', 'create_rectangle', 'create_oval', 'create_polygon',
                   'create_arc', 'create_text', 'create_image', 'create_window',
                   'create_bitmap'):
            setattr(cv, nm, self._sc_fn(getattr(cv, nm), sc))
        orig_coords = cv.coords
        def coords_sc(item, *a, **k):
            return orig_coords(item, *[v * sc for v in a], **k)
        cv.coords = coords_sc

    def _sc_fn(self, orig, sc):
        def fn(*a, **k):
            if 'font' in k:
                try:
                    f = tuple(k['font'])
                    k['font'] = tuple([f[0], max(5, int(round(f[1] * sc)))] + list(f[2:]))
                except Exception:
                    pass
            return orig(*[v * sc for v in a], **k)
        return fn

    def on_move(self, e):
        self.act_t = 0.0
        self.mx, self.my = e.x / self.sc, e.y / self.sc

    def mark_spring(self, on):
        if self.spring_state == on:
            return
        self.spring_state = on
        st = 'normal' if on else 'hidden'
        for it in self.spring:
            self.cv.itemconfigure(it, state=st)

    def spawn(self, idx=None, boss=False, at=None):
        m = MAPS[self.map_i]
        lvf = 1.0 + 0.12 * m.get('ti', self.mtier())
        tlm = 1.0 + 0.5 * self.lun_n if m.get('tower') else 1.0
        if boss:
            x, y = m['boss_pt']
            name, col = m['boss']
            hp = m['hp'] * 8 * tlm
            atk = m['atk'] * 3 * lvf * tlm
            rr = 26
        else:
            x, y = at if at else m['pts'][idx]
            name, col = m['mob']
            hp = m['hp'] * tlm
            atk = m['atk'] * lvf * tlm
            rr = 13
        c = self.cv
        if not boss and len(self.enemies) >= 25:
            return
        e = {'x': x, 'y': y, 'hp': hp, 'max': hp, 'tier': self.mtier(), 'atk': atk,
             'col': col, 'name': name, 'hit': 0, 'r': rr, 'boss': boss,
             'pt': None if boss else ('w' if at else idx), 'spd': m['spd'] * (0.75 if boss else 1),
             'ang': random.uniform(0, 2 * math.pi)}
        e['body'] = c.create_oval(0, 0, 0, 0, fill=col, outline=('#e8c060' if boss else '#2b2b2b'),
                                  width=(3 if boss else 1), tags=('game',))
        e['e1'] = c.create_oval(0, 0, 0, 0, fill='#20201e', outline='', tags=('game',))
        e['e2'] = c.create_oval(0, 0, 0, 0, fill='#20201e', outline='', tags=('game',))
        e['bb'] = c.create_rectangle(0, 0, 0, 0, fill='#2b2b2b', outline='', tags=('game',))
        e['b'] = c.create_rectangle(0, 0, 0, 0, fill='#c8463c', outline='', tags=('game',))
        self.enemies.append(e)
        c.tag_raise('pl')

    def rate(self):
        r = 1.0 + 1.0 * self.mul_n
        if self.sea_days >= 27:
            r += 0.2
        return r

    def rate_mul(self):
        r = self.rate()
        base = int(r)
        return base + (1 if random.random() < r - base else 0)

    def drop(self, x, y, tier, name, owner=None):
        k = random.random()
        if self.play_t < 90 and self.drops < 3:
            k = k * 0.3
        if k < 0.66:
            own = MAPS[self.map_i].get('pill')
            multi = MAPS[self.map_i].get('pills')
            if multi and random.random() < 0.55:
                pill = random.choice(multi)
            elif own and random.random() < 0.62:
                pill = own
            else:
                w = [max(1, v) for v in (64 - min(10, tier) * 4, 26 + min(8, tier) * 3,
                                         6 + min(6, tier) * 5, 12, 9)]
                pill = random.choices(["\u5f15\u6c14\u4e39", "\u805a\u6c14\u4e39", "\u51dd\u5143\u4e39", "\u6d17\u9ad3\u4e39", "\u7834\u5883\u4e39"],
                                      weights=w)[0]
            if MAPS[self.map_i].get('dg') and random.random() < 0.3 and not multi:
                pill = "\u9020\u5316\u4e39"
            am = 0.0 if MAPS[self.map_i].get('dg') else 0.02
            if MAPS[self.map_i].get('season') and self.sea_days < 27:
                am *= 2
            if random.random() < am:
                pill = "\u500d\u7387\u4e39"
            elif tier >= 4 and random.random() < 0.05:
                pill = "\u6dec\u4f53\u4e39"
            mul = 1
            if pill not in ("\u9020\u5316\u4e39", "\u500d\u7387\u4e39", "\u6df7\u5143\u4e39", SHEN_PILL):
                mul = self.rate_mul()
            oid = self.cv.create_oval(0, 0, 0, 0, fill=PILLS[pill][2], outline='#ffffff',
                                      width=1, tags=('game',))
            self.items.append({'x': x, 'y': y, 'kind': 'pill', 'name': pill, 'mul': mul,
                               'id': oid, 't': time.time(), 'own': owner})
            self.drops += 1
            return
        if k < 0.96:
            q = random.choices(range(5), weights=[46, 30, 15, 7, 2])[0]
            it = self.make_eq(q, tier, random.randrange(6))
            it['app'] = False
            oid = self.cv.create_polygon(0, 0, 0, 0, 0, 0, 0, 0, fill='#8a8070',
                                         outline='#ffffff', tags=('game',))
            self.items.append({'x': x, 'y': y, 'kind': 'eq', 'eq': it, 'id': oid})
            self.drops += 1

    def pet_cast(self):
        if not self.pet or not self.pets.get(self.pet):
            return False
        sk = PET_SKILL.get(self.pet)
        if not sk:
            return False
        nm, kind, val, cd, desc = sk
        lv = self.pets[self.pet]
        atk = self.st[0]
        near = [e for e in self.enemies
                if not e.get('ai') and math.hypot(e['x'] - self.px, e['y'] - self.py) < 430]
        if kind in ('nuke', 'aoe') and not near:
            return False
        if kind == 'heal' and self.hp > self.maxhp * 0.55 and self.poison < 5:
            return False
        mult = 1.0 + 0.05 * lv
        if kind == 'nuke':
            d = max(1, int(atk * val * mult))
            t = min(near, key=lambda v: math.hypot(v['x'] - self.px, v['y'] - self.py))
            t['hp'] -= d
            t['hit'] = 0.15
            t['aggro'] = 1
            ex, ey = t['x'], t['y']
            tid = self.cv.create_text(0, 0, text="%s %s" % (nm, fmtn(d)), fill='#ffd166',
                                      font=(F, 10, 'bold'), tags=('game',))
            self.texts.append({'x': ex, 'y': ey - 26, 'id': tid, 't': 0.8})
            self.spark(ex, ey, 6, '#ffd166')
        elif kind == 'aoe':
            d = max(1, int(atk * val * mult))
            n = 0
            for e in near:
                if math.hypot(e['x'] - self.px, e['y'] - self.py) < 240:
                    e['hp'] -= d
                    e['hit'] = 0.15
                    e['aggro'] = 1
                    n += 1
            self.spark(self.px, self.py, 14, '#ff9a5c')
            tid = self.cv.create_text(0, 0, text="%s %s\u00d7%d" % (nm, fmtn(d), n),
                                      fill='#ff9a5c', font=(F, 10, 'bold'), tags=('game',))
            self.texts.append({'x': self.px, 'y': self.py - 56, 'id': tid, 't': 0.9})
        elif kind == 'heal':
            g = max(1, int(self.maxhp * val * mult))
            self.hp = min(self.maxhp, self.hp + g)
            self.poison = max(0, self.poison - 6)
            tid = self.cv.create_text(0, 0, text="%s +%s" % (nm, fmtn(g)), fill='#8ad0a0',
                                      font=(F, 10, 'bold'), tags=('game',))
            self.texts.append({'x': self.px, 'y': self.py - 46, 'id': tid, 't': 1.0})
        elif kind == 'guard':
            self.guard_t = 8.0
            self.spark(self.px, self.py, 10, '#8ac2f0')
            self.say("\u7075\u5ba0\u00b7%s\u3000\u51cf\u4f24 %d%% \u6301\u7eed 8 \u79d2" % (nm, int((val + 0.02 * lv) * 100)))
            self.guard_t_val = val + 0.02 * lv
        elif kind == 'crit':
            self.crit_buff = val + 0.01 * lv
            self.crit_t = 8.0
            self.refresh_stats()
            self.spark(self.px, self.py, 12, '#ffe28a')
            self.say("\u7075\u5ba0\u00b7%s\u3000\u66b4\u51fb +%.1f%% \u6301\u7eed 8 \u79d2" % (nm, (val + 0.01 * lv) * 100))
        elif kind == 'yuan':
            g = max(1, int(val * mult * (1 + self.mtier() * 0.5)))
            self.yuan += g
            tid = self.cv.create_text(0, 0, text="%s \u4e39\u5143+%s" % (nm, fmtn(g)), fill='#7be0d8',
                                      font=(F, 10, 'bold'), tags=('game',))
            self.texts.append({'x': self.px, 'y': self.py - 46, 'id': tid, 't': 1.0})
        elif kind == 'cleanse':
            d = int(self.poison * val)
            self.poison = max(0, self.poison - d)
            self.say("\u7075\u5ba0\u00b7%s\u3000\u4e39\u6bd2 -%d" % (nm, d))
        else:
            return False
        return True

    def pickup(self, it, n=None):
        if it['kind'] == 'pill':
            self.sfx('drop')
            if n is None:
                n = max(1, int(it.get('mul', 1)))
            n = max(0, min(int(n), PILL_CAP - self.inv.get(it['name'], 0)))
            if n <= 0:
                return
            self.inv[it['name']] = self.inv.get(it['name'], 0) + n
            self.pill_get += 1
            if getattr(self, 'idle', False):
                self.idle_pill = getattr(self, 'idle_pill', 0) + n
            self.say("\u7206\u4e39\uff1a\u83b7\u5f97\u3010%s\u3011%s%s" % (it['name'], ('x%d' % n) if n > 1 else '',
                                            "\u3000\u672a\u670d\u7528\u4e0d\u52a0\u500d\u7387" if it['name'] == "\u500d\u7387\u4e39" else ''))
            if self.bag_open:
                self.draw_bag()
        else:
            eq = it['eq']
            cur = self.equip[eq['slot']]
            if not eq.get('app', False):
                self.to_bag(eq)
                return
            if cur is None or self.score(eq) > self.score(cur):
                self.equip[eq['slot']] = eq
                self.say("\u62fe\u53d6 %s\u00b7%s\uff0c\u5df2\u7a7f\u6234" % (QUAL[eq['q']][0], EQUIP_N[eq['slot']]))
                if cur:
                    self.to_bag(cur)
                self.refresh_stats()
                self.hp = min(self.hp, self.maxhp)
                self.reset_bag_panels()
                self.refresh_bag_panels()
            else:
                self.to_bag(eq)

    def to_bag(self, eq):
        if len(self.bag) >= BAG_CAP:
            y = 2 + eq['q'] * 3
            self.yuan += y
            self.say("\u5305\u6ee1\u5206\u89e3 %s\u00b7%s +%d\u4e39\u5143" % (QUAL[eq['q']][0], EQUIP_N[eq['slot']], y))
        else:
            self.bag.append(eq)
            self.say("\u5165\u5305 %s\u00b7%s" % (QUAL[eq['q']][0], EQUIP_N[eq['slot']]))

    def eat(self, name):
        if self.inv.get(name, 0) <= 0:
            return False
        lm = 1 + 0.05 * getattr(self, 'lun', 0)
        mult = (1.25 if getattr(self, 'ling_on', False) else 1.0) \
            * float(getattr(self, 'sea_pill', 1.0))
        self.inv[name] -= 1
        self.sea_eat = getattr(self, 'sea_eat', 0) + 1
        if self.inv[name] <= 0:
            self.inv.pop(name, None)
        self.eaten += 1
        if name == "\u500d\u7387\u4e39":
            self.mul_n += 1
            self.sea_mul_n = getattr(self, 'sea_mul_n', 0) + 1
            self.refresh_stats()
            if not getattr(self, '_silent', False):
                self.toast("\u500d \u7387 \u4e39", "\u6389\u843d\u500d\u7387 +1", "\u5f53\u524d x%.0f" % self.rate())
                self.say("\u670d\u4e0b\u500d\u7387\u4e39\u3000\u6389\u843d\u500d\u7387 +1\u3000\u5f53\u524d x%.0f" % self.rate())
            return True
        if name == "\u6d17\u9ad3\u4e39":
            self.poison = max(0, self.poison - int(45 * lm * mult))
            self.refresh_stats()
            if not getattr(self, '_silent', False):
                self.say("\u670d\u4e0b\u6d17\u9ad3\u4e39\u3000\u4e39\u6bd2 -%d" % int(45 * lm * mult))
            return True
        if name in ("\u9020\u5316\u4e39", "\u6df7\u5143\u4e39", "\u6dec\u4f53\u4e39", WUJI, SHEN_PILL):
            base = {"\u9020\u5316\u4e39": 0.01, "\u6df7\u5143\u4e39": 0.03, "\u6dec\u4f53\u4e39": 0.005, WUJI: 0.02, SHEN_PILL: 0.04}[name]
            g = base * lm * mult
            self.grow += g
            if name == "\u9020\u5316\u4e39":
                self.sea_zao = getattr(self, 'sea_zao', 0) + 1
            elif name not in (WUJI, SHEN_PILL):
                self.quench_n += 1
            self.bcp = getattr(self, 'bcp', 0) + 1
            self.refresh_stats()
            if not getattr(self, '_silent', False):
                self.toast(name, "\u6c38\u4e45\u57fa\u7840\u5c5e\u6027 +%.2f%%" % (g * 100),
                           "\u8f6e\u56de\u52a0\u6210 +%d%%\u3000\u57fa\u7840\u5c5e\u6027\u4e0a\u9650 +2%%" % int((lm - 1) * 100))
                self.say("\u670d\u4e0b%s\u3000\u6c38\u4e45\u57fa\u7840\u5c5e\u6027 +%.2f%%" % (name, g * 100))
            return True
        fa, fd, fh = pill_flat(name)
        if name == "\u7834\u5883\u4e39":
            fa, fd, fh = 3, 2, 12
        sc = lm * mult
        self.fatk += max(1, int(fa * sc))
        if fd:
            self.fdf += max(1, int(fd * sc))
        self.fhp += max(2, int(fh * sc))
        b = pill_boost(name) * sc
        if b > 0:
            self.grow += b
        p = PILLS[name][1]
        self.poison = max(0, min(poison_cap(self.tier), self.poison + p))
        self.yuan += YUAN.get(name, 1)
        self.refresh_stats()
        if not getattr(self, '_silent', False):
            tid = self.cv.create_text(0, 0, text=name, fill=PILLS[name][2],
                                      font=(F, 10, 'bold'), tags=('game',))
            self.texts.append({'x': self.px, 'y': self.py - 40, 'id': tid, 't': 1.2,
                               'follow': True, 'oy': -40})
            self.say("\u670d\u4e0b%s\u3000\u653b\u51fb +%d\u3000\u6c14\u8840 +%d" % (name, max(1, int(fa * sc)),
                                                   max(2, int(fh * sc))))
        return True

    def try_eat(self, dt):
        self.eat_timer += dt
        if self.eat_timer < 0.8:
            return
        self.eat_timer = 0
        if not self.auto_eat:
            return
        cap = poison_cap(self.tier)
        if self.poison / cap > 0.62 and self.inv.get("\u6d17\u9ad3\u4e39"):
            self.eat("\u6d17\u9ad3\u4e39")
            return
        if self.inv.get("\u6dec\u4f53\u4e39"):
            self.eat("\u6dec\u4f53\u4e39")
            return
        for n in ("\u51dd\u5143\u4e39", "\u805a\u6c14\u4e39", "\u5f15\u6c14\u4e39"):
            if self.inv.get(n) and self.poison / cap < 0.6:
                self.eat(n)
                return

    def sync_realm(self):
        moved = 0
        while self.tier < len(REALM) - 1 and self.power() >= realm_floor(self.tier + 1) \
                and moved < 6:
            self.tier += 1
            self.refresh_stats()
            self.maxhp = self.st[2]
            self.hp = self.maxhp
            moved += 1
            self.say("\u5883\u754c\u63d0\u5347 \u2192 %s\u3000\u6218\u529b %s" % (REALM[self.tier], fmtn(self.power())))
        req = exp_req(self.tier)
        self.exp = max(0, min(req, int(self.power())))
        if moved:
            self.spark(self.px, self.py, 8, '#ffe28a')
            self.sfx('realm')

    def melt(self):
        for lo, hi in (("\u51dd\u5143\u4e39", "\u7834\u5883\u4e39"), ("\u805a\u6c14\u4e39", "\u51dd\u5143\u4e39"), ("\u5f15\u6c14\u4e39", "\u805a\u6c14\u4e39")):
            if self.inv.get(lo, 0) >= 3:
                self.inv[lo] -= 3
                if self.inv[lo] <= 0:
                    self.inv.pop(lo)
                self.inv[hi] = self.inv.get(hi, 0) + 1
                tid = self.cv.create_text(0, 0, text="\u7194\u6210 " + hi, fill=PILLS[hi][2],
                                          font=(F, 10, 'bold'), tags=('game',))
                self.texts.append({'x': self.px, 'y': self.py - 46, 'id': tid, 't': 1.2,
                                   'follow': True, 'oy': -46})
                self.say("\u7194\u4e39\uff1a%s\u00d73 \u2192 %s\u00d71" % (lo, hi))
                return
        self.say("\u7194\u4e39\u5931\u8d25\uff1a\u9700\u540c\u540d\u4e39\u836f 3 \u9897")

    def melt_all(self):
        made = {}
        n = 0
        for _r in range(40):
            ch = False
            for lo, hi in (("\u5f15\u6c14\u4e39", "\u805a\u6c14\u4e39"), ("\u805a\u6c14\u4e39", "\u51dd\u5143\u4e39"), ("\u51dd\u5143\u4e39", "\u7834\u5883\u4e39")):
                while self.inv.get(lo, 0) >= 3:
                    self.inv[lo] -= 3
                    if self.inv[lo] <= 0:
                        self.inv.pop(lo)
                    self.inv[hi] = self.inv.get(hi, 0) + 1
                    made[hi] = made.get(hi, 0) + 1
                    n += 1
                    ch = True
            if not ch:
                break
        if not n:
            self.say("\u4e00\u952e\u7194\u4e39\uff1a\u6ca1\u6709\u53ef\u7194\u7684\u4e39\u836f\u3000\u540c\u540d 3 \u9897\u624d\u80fd\u7194")
            return
        sub = "\u3000".join("%s\u00d7%d" % (k, v) for k, v in made.items())
        self.toast("\u4e00 \u952e \u7194 \u4e39", "\u5171\u7194\u6210 %d \u9897" % n, sub)
        self.say("\u4e00\u952e\u7194\u4e39\uff1a%s" % sub)
        self.save_game()

    def update(self, dt):
        if getattr(self, 'inbox', None):
            q = self.inbox[:24]
            del self.inbox[:24]
            for kind, d in q:
                try:
                    self.on_remote(kind, d)
                except Exception:
                    pass
        if self.pvp_cd > 0:
            self.pvp_cd = max(0.0, self.pvp_cd - dt)
        if self.frame % 30 == 0:
            try:
                self.ai_update()
            except Exception:
                pass
        self.idle_step = 0.0002 + 0.0001 * self.map_i
        mx = my = 0
        if self.stop_t > 0:
            self.stop_t -= dt
            dt *= 0.35
        self.act_t += dt
        self.sea_t += dt
        if self.sea_t >= 1.0:
            self.sea_t = 0.0
            self.sea_tick()
        if self.idle:
            cx, cy = self.pool_xy
            ix, iy = cx - self.px, cy - self.py
            if math.hypot(ix, iy) > 50:
                mx, my = ix, iy
            self.grow_t += dt
            if self.grow_t >= 5.0:
                self.grow_t -= 5.0
                step = 0.0010 + 0.0002 * self.mtier()
                self.grow += step
                self.refresh_stats()
                self.say("\u6302\u673a\u6dec\u4f53\u3000\u57fa\u7840\u5c5e\u6027 +%.2f%%\uff08%s\uff0c\u7d2f\u8ba1 +%.2f%%\uff09"
                         % (step * 100, MAPS[self.map_i]['name'], self.grow * 100))
            self.idle_t += dt
            self.idle_yuan_t += dt
            if self.idle_yuan_t >= 2.0:
                self.idle_yuan_t -= 2.0
                gain = 1 + self.mtier() // 10
                self.yuan += gain
                self.idle_yuan += gain
            self.idle_p += dt
            if self.idle_p >= 30.0:
                self.idle_p = 0.0
                self.grow += 0.002
        if self.shot:
            if self.tgt not in self.enemies:
                self.tgt = None
            if self.tgt is None and self.enemies:
                self.tgt = min(self.enemies, key=lambda v: math.hypot(v['x'] - self.px, v['y'] - self.py))
            if self.tgt:
                mx, my = self.tgt['x'] - self.px, self.tgt['y'] - self.py
        else:
            if 'w' in self.keys or 'up' in self.keys:
                my -= 1
            if 's' in self.keys or 'down' in self.keys:
                my += 1
            if 'a' in self.keys or 'left' in self.keys:
                mx -= 1
            if 'd' in self.keys or 'right' in self.keys:
                mx += 1
        if mx or my:
            n = math.hypot(mx, my)
            sp = 220 if self.idle else 250
            self.px = min(WORLD_W - 24, max(24, self.px + mx / n * sp * dt))
            self.py = min(WORLD_H - 24, max(24, self.py + my / n * sp * dt))

        if self.shot and self.tgt:
            self.aim = math.atan2(self.tgt['y'] - self.py, self.tgt['x'] - self.px)
        elif self.idle:
            if self.enemies:
                t = min(self.enemies, key=lambda v: math.hypot(v['x'] - self.px,
                                                               v['y'] - self.py))
                self.aim = math.atan2(t['y'] - self.py, t['x'] - self.px)
        elif not self.shot:
            self.aim = math.atan2(self.my - CY, self.mx - W // 2)

        tw_map = MAPS[self.map_i].get('tower')
        if self.inst:
            self.inst_tick(dt)
        elif tw_map:
            pass
        elif MAPS[self.map_i].get('func'):
            pass
        elif self.wv_left > 0:
            self.wv_acc += dt
            if self.wv_acc >= 0.05:
                self.wv_acc = 0.0
                self.wv_left -= 1
                bx, by = MAPS[self.map_i]['spawn_pt']
                if len(self.enemies) < 25:
                    self.spawn(at=(bx + random.uniform(-80, 80), by + random.uniform(-80, 80)))
                if self.wv_left <= 0:
                    self.wv_left = 0
                    self.wv_t = 10.0
        else:
            self.wv_t -= dt
            if self.wv_t <= 0:
                sx, sy = MAPS[self.map_i]['spawn_pt']
                if math.hypot(self.px - sx, self.py - sy) < 700:
                    self.wv_left = max(0, 25 - len(self.enemies))
                    self.wv_acc = 0.0
                self.wv_t = 10.0
        if not self.inst and not tw_map:
            if self.boss_t > 0:
                self.boss_t = max(0.0, self.boss_t - dt)
            bx, by = MAPS[self.map_i]['boss_pt']
            if (self.boss_t <= 0 and not any(e.get('boss') for e in self.enemies)
                    and not MAPS[self.map_i].get('func')
                    and math.hypot(self.px - bx, self.py - by) < 700):
                self.spawn(boss=True)

        if not self.inst:
            sx, sy = MAPS[self.map_i]['spawn_pt']
            self.mark_spring(not MAPS[self.map_i].get('tower')
                             and math.hypot(self.px - sx, self.py - sy) < 820)
        if self.frame % 2 == 0:
            atk, df, mh, pr = self.refresh_stats()
        else:
            atk, df, mh, pr = self.st
        if self.frame % 4 == 0:
            self.sync_realm()
        if self.weak > 0:
            self.weak = max(0.0, self.weak - dt)
        self.atk_timer += dt
        if self.atk_timer > 0.45 and (self.enemies or getattr(self, 'peers', None)):
            self.atk_timer = 0
            near = None
            best = 999
            for e in self.enemies:
                if e.get('ai') is not None:
                    continue
                d = math.hypot(e['x'] - self.px, e['y'] - self.py)
                da = abs((math.atan2(e['y'] - self.py, e['x'] - self.px) - self.aim + math.pi)
                         % (2 * math.pi) - math.pi)
                if da < 0.62 and d < 160 and d < best:
                    best = d
                    near = e
            if near:
                base = ((atk - near['tier'] * 2) * (1 + min(0.6, self.combo * 0.03))
                        * (1 + self.dmgk) * random.uniform(0.95, 1.05))
                crit = random.random() < self.crit
                if crit:
                    base *= 2
                dmg = max(1, int(base))
                near['hp'] -= dmg
                near['hit'] = 0.15
                near['aggro'] = 1
                self.sfx('hit')
                self.shake = min(13.0, self.shake + (8.0 if crit else 3.4))
                self.spark(near['x'], near['y'], 5 if crit else 2,
                           '#ffd166' if crit else '#ffe0a0')
                if near['hp'] <= 0:
                    self.shake = min(16.0, self.shake + 4.5)
                    self.spark(near['x'], near['y'], 11, near.get('col', '#e8d08a'))
                    self.stop_t = 0.05
                if self.drain > 0 and self.hp < self.maxhp:
                    before = self.hp
                    self.hp = min(self.maxhp, self.hp + dmg * self.drain)
                    self.hsum += self.hp - before
                tid = self.cv.create_text(0, 0, text=(fmtn(dmg) if not crit
                                                     else "\u66b4 " + fmtn(dmg)),
                                          fill=('#ffd166' if crit else '#ffeab4'),
                                          font=(F, 11 if crit else 10, 'bold'), tags=('game',))
                self.texts.append({'x': near['x'], 'y': near['y'] - 18, 'id': tid, 't': 0.7})
        if self.pet and self.pets.get(self.pet):
            lv = self.pets[self.pet]
            px0 = getattr(self, 'pet_x', self.px)
            py0 = getattr(self, 'pet_y', self.py)
            tgt = None
            cands = [e for e in self.enemies if e.get('ai') is None]
            if cands:
                tgt = min(cands, key=lambda v: math.hypot(v['x'] - px0, v['y'] - py0))
                if math.hypot(tgt['x'] - px0, tgt['y'] - py0) > 560:
                    tgt = None
            if tgt:
                dx, dy = tgt['x'] - px0, tgt['y'] - py0
                dd = math.hypot(dx, dy) + 0.001
                if dd > 42:
                    stp = min((300 + 14 * lv) * dt, dd)
                    px0 += dx / dd * stp
                    py0 += dy / dd * stp
                else:
                    self.pet_cd += dt
                    if self.pet_cd >= 1.2:
                        self.pet_cd = 0.0
                        pd = max(1, int(atk * (0.25 + 0.06 * lv)))
                        tgt['hp'] -= pd
                        tgt['hit'] = 0.1
                        tgt['aggro'] = 1
                        tid = self.cv.create_text(0, 0, text="\u5ba0 %s" % fmtn(pd), fill='#e8a0c0',
                                                  font=(F, 9, 'bold'), tags=('game',))
                        self.texts.append({'x': tgt['x'], 'y': tgt['y'] - 30, 'id': tid,
                                           't': 0.6})
            else:
                ang = self.frame * 0.05
                tx = self.px + 50 * math.cos(ang)
                ty = self.py + 44 * math.sin(ang)
                dx, dy = tx - px0, ty - py0
                dd = math.hypot(dx, dy)
                if dd > 4:
                    stp = min((300 + 14 * lv) * dt, dd)
                    px0 += dx / dd * stp
                    py0 += dy / dd * stp
            self.pet_x = min(WORLD_W - 20, max(20, px0))
            self.pet_y = min(WORLD_H - 20, max(20, py0))
            self.pet_sk = max(0.0, self.pet_sk - dt)
            if self.pet_sk <= 0 and self.pet_cast():
                self.pet_sk = PET_SKILL.get(self.pet, ('', '', 0, 10.0, ''))[3]
        if getattr(self, 'ling_cd', 0.0) > 0:
            self.ling_cd = max(0.0, self.ling_cd - dt)
        if getattr(self, 'crit_t', 0.0) > 0:
            self.crit_t = max(0.0, self.crit_t - dt)
            if self.crit_t == 0:
                self.refresh_stats()
        if getattr(self, 'guard_t', 0.0) > 0:
            self.guard_t = max(0.0, self.guard_t - dt)

        dead = []
        for e in self.enemies:
            e['hit'] = max(0, e['hit'] - dt)
            if e.get('ai') is not None:
                mons = [o for o in self.enemies if o.get('ai') is None and not o.get('inst')]
                if mons:
                    t = min(mons, key=lambda o: math.hypot(o['x'] - e['x'], o['y'] - e['y']))
                    dx, dy = t['x'] - e['x'], t['y'] - e['y']
                    d = math.hypot(dx, dy) + 0.001
                    e['aggro'] = 1
                    if d > 30:
                        e['x'] = min(WORLD_W - 20, max(20, e['x'] + dx / d * e['spd'] * dt))
                        e['y'] = min(WORLD_H - 20, max(20, e['y'] + dy / d * e['spd'] * dt))
                    else:
                        e['ai_atk'] = e.get('ai_atk', 0.0) + dt
                        if e['ai_atk'] >= 1.1:
                            e['ai_atk'] = 0.0
                            t['hp'] -= max(1, int(e['atk'] * 0.8))
                            t['hit'] = 0.12
                            t['aggro'] = 1
                else:
                    e['wan'] = e.get('wan', random.uniform(0, 2 * math.pi)) + dt * 0.6
                    e['x'] = min(WORLD_W - 20, max(20, e['x'] + math.cos(e['wan']) * e['spd'] * dt * 0.35))
                    e['y'] = min(WORLD_H - 20, max(20, e['y'] + math.sin(e['wan']) * e['spd'] * dt * 0.35))
            else:
                tx, ty, kind, ref = self.monster_target(e)
                dx, dy = tx - e['x'], ty - e['y']
                d = math.hypot(dx, dy) + 0.001
                if d > 8:
                    e['x'] = min(WORLD_W - 20, max(20, e['x'] + dx / d * e['spd'] * dt))
                    e['y'] = min(WORLD_H - 20, max(20, e['y'] + dy / d * e['spd'] * dt))
                if not self.idle and self.inv_t <= 0 and random.random() < dt * 0.9:
                    if kind == 'player' and math.hypot(self.px - e['x'], self.py - e['y']) < 40:
                        raw = e['atk']
                        red = df / (df + raw * 4.0) if raw > 0 else 0.0
                        hd = max(1, int(round(raw * (1.0 - 0.75 * red) * (1.0 - 0.75 * (1.0 - 0.75 * red)))))
                        if getattr(self, 'guard_t', 0) > 0:
                            hd = max(1, int(hd * (1 - min(0.8, getattr(self, 'guard_t_val', 0)))))
                        hd = min(hd, self.maxhp * 0.5)
                        self.hp -= hd
                        self.shake = min(16.0, self.shake + 5.5)
                        self.dmg_flash = 0.22
                        self.pnum(hd, True)
                    elif kind == 'ai' and ref and math.hypot(ref['x'] - e['x'], ref['y'] - e['y']) < 40:
                        ref['hp'] -= max(1, int(e['atk'] * 0.8))
                        ref['hit'] = 0.12
                        ref['killer'] = 'monster'
                    elif kind == 'peer' and ref and math.hypot(ref['x'] - e['x'], ref['y'] - e['y']) < 40:
                        pdmg = max(1, int(e['atk'] * 0.8))
                        try:
                            self.outq.append((json.dumps({'to': ref.get('id', ''),
                                'from': getattr(self, 'pid', ''), 'by': e['name'], 'dmg': pdmg}).encode(), PVP_URL))
                        except Exception:
                            pass
            if e['hp'] <= 0:
                dead.append(e)
        for e in dead:
            self.enemies.remove(e)
            for k in ('body', 'e1', 'e2', 'bb', 'b', 'nm'):
                if e.get(k):
                    self.cv.delete(e[k])
            if e.get('ai') is not None:
                st = self.ai_bot[e['ai']]
                st['dead'] = True
                st['t'] = time.time() + 12
                st['respawn'] = time.time() + 12
                for _k in range(3):
                    self.drop(e['x'], e['y'], self.mtier(), st['name'], owner='ai%d' % e['ai'])
                if e.get('killer') == 'player':
                    self.say("\u6563\u4fee\u3010%s\u3011\u88ab\u4f60\u6253\u5012\u3000\u7206\u51fa\u4e39\u836f \u00d73" % st['name'])
                else:
                    self.say("\u6563\u4fee\u3010%s\u3011\u88ab\u5996\u517d\u51fb\u5012\u3000\u7206\u51fa\u4e39\u836f \u00d73" % st['name'])
                continue
            self.kills += 1
            self.mk_add(e.get('name'))
            self.sea_kill += 1
            if getattr(self, 'ling_on', False):
                self.sea_ling += 1
                self.ling_kill_n = getattr(self, 'ling_kill_n', 0) + 1
            self.sea += 1
            if e.get('inst'):
                if e.get('iboss'):
                    self.dg_clear += 1
                    self.sea_dg_n = getattr(self, 'sea_dg_n', 0) + 1
                    self.sea_dg = self.sea_dg_n
                    self.sea_dg3 = min(3, self.sea_dg_n)
                    self.sea += 40
                    self.yuan += int(80 * self.sea_mul)
                    self.pet_gain()
                    self.inv[WUJI] = self.inv.get(WUJI, 0) + 1
                    for _k in range(3):
                        it = self.make_eq(random.choice([2, 3, 3, 4]), self.map_i,
                                          random.randrange(6))
                        self.to_bag(it)
                    self.inst_clear()
                    self.say("\u79d8\u5883\u901a\u5173\uff01\u4e39\u5143 +80\u3001\u5b9d\u5668 \u00d73\u3001\u7075\u5ba0 +1\u3001\u65e0\u6781\u9b54\u4e39 \u00d71")
                else:
                    self.tw_floor += 1
                    self.tw_best = max(self.tw_best, self.tw_floor)
                    self.sea_tw_n = getattr(self, 'sea_tw_n', 0) + 1
                    self.tw_clear_n = getattr(self, 'tw_clear_n', 0) + 1
                    self.sea_tw = self.sea_tw_n
                    self.sea += 15
                    gain = int((8 + self.tw_floor * 3) * self.sea_mul)
                    self.yuan += gain
                    self.drop(e['x'], e['y'], min(len(MAPS) - 1, 2 + self.tw_floor // 4), e['name'])
                    if self.tw_floor % 5 == 0:
                        self.pet_gain()
                        for _k in range(2):
                            self.to_bag(self.make_eq(random.choice([2, 3, 4]), self.map_i,
                                                     random.randrange(6)))
                        self.say("\u901a\u5929\u5854 \u7b2c%d\u5c42 \u7a81\u7834\uff01\u4e39\u5143 +%d\u3001\u7075\u5ba0 +1\u3001\u5b9d\u5668 \u00d72"
                                 % (self.tw_floor, gain))
                    else:
                        self.say("\u901a\u5929\u5854 \u7b2c%d\u5c42 \u901a\u8fc7\u3000\u4e39\u5143 +%d" % (self.tw_floor, gain))
                    if self.inst:
                        self.inst['t'] = 0.8
                self.sea_tick()
                continue
            if e.get('boss'):
                self.boss_t = 40.0
                if self.map_i not in self.boss_kill:
                    self.boss_kill.add(self.map_i)
                    self.yuan += 40
                    for _k in range(3):
                        pn = random.choice(["\u51dd\u5143\u4e39", "\u805a\u6c14\u4e39", "\u805a\u6c14\u4e39", "\u6d17\u9ad3\u4e39"])
                        self.inv[pn] = self.inv.get(pn, 0) + 1
                    self.say("\u9996\u6740 %s\uff01\u4e39\u5143 +40\u3001\u4e39\u836f \u00d73" % e['name'])
                else:
                    self.say("\u51fb\u6740 %s\uff01" % e['name'])
                for _ in range(3):
                    self.drop(e['x'], e['y'], self.mtier(), e['name'])
                    self.drop(e['x'] + 20, e['y'] + 10, self.mtier(), e['name'])
                self.day_roll()
                if self.map_i not in self.bdn and not MAPS[self.map_i].get('dg'):
                    self.bdn.append(self.map_i)
                    gn = 20 + 10 * self.mtier()
                    self.yuan += gn
                    pl = MAPS[self.map_i].get('pill')
                    if pl and pl in PILLS and pl != "\u500d\u7387\u4e39":
                        self.inv[pl] = self.inv.get(pl, 0) + 1
                    self.toast("\u6bcf \u65e5 \u60ac \u8d4f", MAPS[self.map_i]['name'] + " \u9547\u5b88\u544a\u7834",
                               "\u4e39\u5143 +%s" % fmtn(gn))
                if MAPS[self.map_i].get('season'):
                    self.sea_lb += 1
                    self.yuan += 60
                    for _ in range(3):
                        self.drop(e['x'] - 20, e['y'] - 12, self.mtier(), e['name'])
                    self.say("%s \u8d5b\u5b63\u9650\u5b9a BOSS \u51fb\u6740\u3000\u4e39\u5143 +60" % MAPS[self.map_i]['name'])
                continue
            if MAPS[self.map_i].get('season'):
                self.sea_lim += 1
                self.drop(e['x'] + 14, e['y'] - 10, e['tier'], e['name'])
            self.combo += 1
            self.combo_t = 3.2
            if self.combo == 5:
                self.combo_win += 1
            if self.combo > self.combo_max:
                self.combo_max = self.combo
            self.drop(e['x'], e['y'], e['tier'], e['name'])

        for it in self.items[:]:
            dx, dy = self.px - it['x'], self.py - it['y']
            d = math.hypot(dx, dy) + 0.001
            if self.idle:
                if d < 420:
                    it['x'] += dx / d * 700 * dt
                    it['y'] += dy / d * 700 * dt
                if d < 28 and it.get('lock', 0) <= time.time():
                    self.items.remove(it)
                    self.cv.delete(it['id'])
                    self.pickup(it)

        if self.idle and self.frame % 20 == 0:
            self.pickup_near(300)

        for t in self.texts[:]:
            t['t'] -= dt
            if t['t'] <= 0:
                self.cv.delete(t['id'])
                if t.get('sid'):
                    self.cv.delete(t['sid'])
                self.texts.remove(t)
            elif t.get('follow'):
                t['oy'] = t.get('oy', -40) - 42 * dt
                if t.get('drift'):
                    t['ox'] = t.get('ox', 0.0) + t['drift'] * dt
                    t['drift'] *= 0.90
            elif not t.get('still'):
                t['y'] -= 42 * dt

        if self.shake > 0:
            self.shake = max(0.0, self.shake - dt * 42)
        if self.dmg_flash > 0:
            self.dmg_flash = max(0.0, self.dmg_flash - dt)
        for p in self.fx[:]:
            p['t'] -= dt
            if p['t'] <= 0:
                self.cv.delete(p['id'])
                self.fx.remove(p)
                continue
            p['x'] += p['vx'] * dt
            p['y'] += p['vy'] * dt
            p['vx'] *= 0.93
            p['vy'] *= 0.93
        if self.combo_t > 0:
            self.combo_t -= dt
            if self.combo_t <= 0:
                self.combo_t = 0.0
                self.combo = 0
        if self.inv_t > 0:
            self.inv_t = max(0, self.inv_t - dt)

        if self.hp <= 0:
            self.hp = self.maxhp
            ly = int(self.yuan * 0.3)
            self.yuan = max(0, self.yuan - ly)
            lost_pill = ''
            cnt = 0
            for k2, v2 in list(self.inv.items()):
                if v2 <= 0:
                    continue
                cnt += v2
                if cnt <= 60:
                    a0 = random.uniform(0, 2 * math.pi)
                    rr = random.uniform(24, 96)
                    oid = self.cv.create_oval(0, 0, 0, 0, fill=PILLS.get(k2, (0, 0, '#fff'))[2],
                                              outline='#ffffff', width=1, tags=('game',))
                    self.items.append({'x': self.px + rr * math.cos(a0),
                                       'y': self.py + rr * math.sin(a0),
                                       'kind': 'pill', 'name': k2, 'mul': v2,
                                       'id': oid, 't': time.time() + 90,
                                       'lock': time.time() + 3.0})
            if cnt:
                lost_pill = "\u3000\u4e39\u836f\u7206\u843d\u539f\u5730 \u00d7%d\uff08\u6309 F \u6361\u56de\uff09" % cnt
            self.inv = {}
            self.combo = 0
            self.combo_t = 0.0
            self.weak = 10.0
            if self.inst:
                kd = self.inst['kind']
                self.inst_clear()
                self.say("\u79d8\u5883\u5931\u8d25\uff0c\u5df2\u9000\u51fa" if kd == 'dg'
                         else "\u901a\u5929\u5854\u6b62\u6b65 \u7b2c %d \u5c42" % (self.tw_floor + 1))
            self.inv_t = 2.0
            tid = self.cv.create_text(W // 2, CY - 80, text="\u5012\u5730\u3000\u539f\u5730\u590d\u6d3b", fill='#e66e5f',
                                      font=(F, 20, 'bold'), tags=('game',))
            self.texts.append({'x': self.px, 'y': self.py, 'id': tid, 't': 1.4, 'still': True})
            self.say("\u5012\u5730\uff1a\u4e39\u5143-%d%s\u3000\u865a\u5f31 10 \u79d2" % (ly, lost_pill))
            self.sfx('die')

        self.hp = min(self.hp, self.maxhp)
        self.play_t += dt
        if self.hsum >= 1:
            self.hsum_t += dt
            if self.hsum_t >= 0.3:
                self.pnum(self.hsum, False)
                self.hsum = 0.0
                self.hsum_t = 0.0
        self.tq_t += dt
        if self.tq_t >= 0.5:
            self.tq_t = 0.0
            self.rank_t += 0.5
            if self.rank_t >= 300:
                self.rank_t = 0.0
                self.rank_push()
            self.day_roll()
            self.check_tasks()
            self.ach_check()
            self.daily_check()
        self.tick_toasts(dt)
        if self.bld_cd:
            for k in list(self.bld_cd):
                v = self.bld_cd[k] - dt
                if v <= 0:
                    self.bld_cd.pop(k)
                else:
                    self.bld_cd[k] = v
        self.try_eat(dt)

    def sea_tick(self):
        sn, nm, days = season_info()
        if getattr(self, 'sea_no', None) not in (None, sn):
            self.sea_no = sn
            self.sea_nm = nm
            self.sea_kill = 0
            self.sea_boss = 0
            self.sea_dg = 0
            self.sea_tw = 0
            self.sea_lim = 0
            self.sea_lb = 0
            self.sea_bld = 0
            self.sea_lun = 0
            self.sea_lun_use = 0
            self.sea_ling_use = 0
            self.sea_mul_n = 0
            self.sea_dg_n = 0
            self.sea_tw_n = 0
            self.sea_zao = 0
            self.sea_lot = 0
            self.sea_ling = 0
            self.sea_eat = 0
            self.sea_pvp = 0
            self.sea_pvp_kill = 0
            self.sea_chat = 0
            self.sea_op = 0
            self.sea_rk = 0
            self.sea = 0
            self.sea_claim = []
        if self.sea_no is None:
            self.sea_no = sn
        if self.sea_nm != nm:
            self.sea_nm = nm
        self.sea_days = days
        self.sea_mul = 1.1 + 0.1 * ((self.sea_no or 1) % 3)
        if days >= 27:
            self.sea_mul += 0.2
        self.sea_pill = 1.2
        self.sea_mn = getattr(self, 'sea_mul_n', 0)
        sr = 1.0 + 1.0 * getattr(self, 'sea_mul_n', 0)
        if days >= 27:
            sr += 0.2
        self.sea_rate = int(round(sr * 10))
        self.sea_dg3 = min(3, getattr(self, 'sea_dg_n', 0))
        b = min(0.5, (self.sea // 100) * 0.01)
        if b != self.sea_buff:
            self.sea_buff = b
            self.refresh_stats()
        claimed = set(self.sea_claim)
        awarded = False
        for i, (nm2, need, key, kind) in enumerate(SEA_ACH):
            if i in claimed or getattr(self, key) < need:
                continue
            self.sea_claim.append(i)
            claimed.add(i)
            self.ach_n = getattr(self, 'ach_n', 0) + 1
            if kind[0] == 'yuan':
                self.yuan += kind[1]
                self.say("\u8d5b\u5b63\u6210\u5c31\u3010%s\u3011\u8fbe\u6210\u3000\u4e39\u5143 +%d" % (nm2, kind[1]))
            else:
                self.inv[kind[1]] = self.inv.get(kind[1], 0) + kind[2]
                self.say("\u8d5b\u5b63\u6210\u5c31\u3010%s\u3011\u8fbe\u6210\u3000%s\u00d7%d" % (nm2, kind[1], kind[2]))
            self.sea += 20
            awarded = True
        if awarded:
            self.save_game()
        self.sea_pending = len(SEA_ACH) - len(claimed)
        if getattr(self, 'world_ready', False) and MAPS[self.map_i].get('season') \
                and MAPS[self.map_i]['season'] != nm:
            self.sea_evict()

    def sea_evict(self):
        old = MAPS[self.map_i]['name']
        if getattr(self, 'inst', None):
            self.inst_clear()
        self.map_i = 0
        self.eq_open = False
        self.bag_open = False
        self.show_map = False
        self.show_info = False
        self.show_season = False
        self.show_pet = False
        self.show_appr = False
        self.show_synth = False
        self.synth_sel = []
        self.synth_confirm = None
        self.appr_off = 0
        self.synth_off = 0
        self.appr_result = None
        self.appr_reveal = 0
        self.appr_timer = None
        self.show_task = False
        self.show_char = False
        for tg in ('mapi', 'seap', 'bagp', 'eqp', 'appp', 'taskp', 'charp', 'setp', 'keyp', 'sysp'):
            self.cv.delete(tg)
        self.idle = False
        self.enemies = []
        self.items = []
        self.texts = []
        self.fx = []
        self.shake = 0.0
        self.dmg_flash = 0.0
        self.stop_t = 0.0
        self.wv_t = 2.0
        self.wv_left = 0
        self.wv_acc = 0.0
        self.boss_t = 5.0
        self.paused = False
        self.px, self.py = WORLD_W // 2, WORLD_H // 2
        self.pet_x, self.pet_y = self.px, self.py
        self.cv.delete('all')
        self.bkey = None
        self.refresh_stats()
        self.build_world()
        self.toast("\u8d5b \u5b63 \u8f6e \u6362", "%s \u5df2\u5173\u95ed" % old, "\u5df2\u9001\u56de %s" % MAPS[self.map_i]['name'])
        self.say("\u8d5b\u5b63\u8f6e\u6362\uff1a%s \u5df2\u5173\u95ed\u3000\u672c\u8f6e\u9650\u5b9a\u56fe\u4e3a %s \u7cfb" % (old, season_info()[1]))

    def pet_gain(self):
        for nm, col, k, per in PETS:
            if nm not in self.pets:
                self.pets[nm] = 1
                if not self.pet:
                    self.pet = nm
                    self.cv.itemconfigure(self.pet_id, fill=col, state='normal')
                    self.cv.itemconfigure(self.pet_tid, text=nm, fill=col, state='normal')
                self.refresh_stats()
                self.hp = min(self.hp, self.maxhp)
                self.say("\u6536\u670d\u7075\u5ba0\u3010%s\u3011" % nm)
                self.save_game()
                return
        nm = self.pet or PETS[0][0]
        if self.pets[nm] < 20:
            self.pets[nm] = min(20, self.pets.get(nm, 0) + 1)
            self.pet_up_n = getattr(self, 'pet_up_n', 0) + 1
            self.say("\u7075\u5ba0\u3010%s\u3011\u5347\u81f3 %d \u7ea7" % (nm, self.pets[nm]))
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        self.save_game()

    def spawn_at(self, x, y, name, col, hp, atk, rr, boss):
        c = self.cv
        e = {'x': max(30, min(WORLD_W - 30, x)), 'y': max(30, min(WORLD_H - 30, y)),
             'hp': hp, 'max': hp, 'tier': self.mtier(), 'atk': atk, 'col': col, 'name': name,
             'hit': 0, 'r': rr, 'boss': False, 'iboss': boss, 'inst': True, 'pt': None,
             'spd': MAPS[self.map_i]['spd'] * 0.9, 'ang': random.uniform(0, 2 * math.pi)}
        e['body'] = c.create_oval(0, 0, 0, 0, fill=col, outline='#e8c060', width=3, tags=('game',))
        e['e1'] = c.create_oval(0, 0, 0, 0, fill='#20201e', outline='', tags=('game',))
        e['e2'] = c.create_oval(0, 0, 0, 0, fill='#20201e', outline='', tags=('game',))
        e['bb'] = c.create_rectangle(0, 0, 0, 0, fill='#2b2b2b', outline='', tags=('game',))
        e['b'] = c.create_rectangle(0, 0, 0, 0, fill='#c8463c', outline='', tags=('game',))
        self.enemies.append(e)
        c.tag_raise('pl')
        return e

    def inst_clear(self):
        for e in self.enemies:
            for k in ('body', 'e1', 'e2', 'bb', 'b'):
                self.cv.delete(e[k])
        self.enemies = []
        self.inst = None

    def inst_start(self, kind):
        if kind == 'tw' and self.power() < MAPS[self.map_i]['req']:
            self.say("\u6218\u529b\u4e0d\u8db3 %d\uff0c\u5148\u63d0\u5347\u518d\u6765\u767b\u5854" % MAPS[self.map_i]['req'])
            return
        self.inst_clear()
        self.inst = {'kind': kind, 'stage': 0, 't': 0.6}
        if kind == 'dg':
            self.say("\u8fdb\u5165\u79d8\u5883\uff1a\u4e09\u6ce2\u7cbe\u82f1 + \u79d8\u4e3b\uff0c\u901a\u5173\u5f97\u5b9d\u5668\u4e0e\u7075\u5ba0")
        else:
            self.say("\u767b\u4e0a\u901a\u5929\u5854\uff1a\u7b2c %d \u5c42%s" % (self.tw_floor + 1,
                                    ("\uff08\u7eed\u4e0a\u6b21\u8fdb\u5ea6\uff09" if self.tw_floor else '')))

    def inst_spawn(self):
        m = MAPS[self.map_i]
        ins = self.inst
        if ins['kind'] == 'dg':
            st = ins['stage']
            n = 5 if st < 3 else 1
            for j in range(n):
                a = 2 * math.pi * j / n + random.uniform(-0.35, 0.35)
                bos = st >= 3
                self.spawn_at(self.px + 300 * math.cos(a), self.py + 300 * math.sin(a),
                              ("\u79d8\u4e3b" if bos else m['mob'][0] + "\u00b7\u7cbe\u82f1"),
                              ('#e0603a' if bos else m['mob'][1]),
                              int(m['hp'] * (2.2 if not bos else 14.0)),
                              int(m['atk'] * (1.5 if not bos else 3.0)),
                              (26 if bos else 14), bos)
            ins['stage'] = st + 1
            ins['t'] = 0.8
        else:
            fl = self.tw_floor + 1
            a = random.uniform(0, 2 * math.pi)
            self.spawn_at(self.px + 260 * math.cos(a), self.py + 260 * math.sin(a),
                          "\u5854\u536b\u00b7%d" % fl, '#c8b04a',
                          int(m['hp'] * (1.4 + fl * 0.35)), int(m['atk'] * (1.3 + fl * 0.12)),
                          15, False)
            ins['t'] = 1e9

    def inst_tick(self, dt):
        ins = self.inst
        if self.enemies:
            return
        if ins['kind'] == 'dg' and ins['stage'] >= 4:
            return
        ins['t'] -= dt
        if ins['t'] > 0:
            return
        self.inst_spawn()

    def render(self):
        c = self.cv
        if not hasattr(self, 'st'):
            self.refresh_stats()
        offx = W // 2 - self.px
        offy = CY - self.py
        ox0, oy0 = offx, offy
        nowt = time.time()
        for tr in [x for x in self.trail if nowt - x['t'] > 1.1]:
            self.cv.delete(tr['id'])
            self.trail.remove(tr)
        def trail_last(who):
            for tr in reversed(self.trail):
                if tr['who'] == who:
                    return tr
            return None
        def add_trail(x, y, who):
            if len(self.trail) >= 30:
                return
            col = '#d8b84a' if who == 0 else '#5aaaf0'
            oid = self.cv.create_oval(-2000, -2000, -2000, -2000, fill=col,
                                       outline='', tags=('game',))
            self.trail.append({'id': oid, 'x': x, 'y': y, 't': nowt, 'who': who})
        lp = trail_last(0)
        if not lp or math.hypot(self.px - lp['x'], self.py - lp['y']) > 18:
            add_trail(self.px, self.py, 0)
        for k, v in list(self.peers.items()):
            if v.get('m') != self.map_i or nowt - v.get('t', 0) >= 20:
                continue
            lv = trail_last(1)
            if not lv or math.hypot(v['x'] - lv['x'], v['y'] - lv['y']) > 18:
                add_trail(v['x'], v['y'], 1)
        for tr in self.trail:
            age = nowt - tr['t']
            kf = max(0.0, 1.0 - age / 1.1)
            r = 2.5 + 5.5 * kf
            sx, sy = tr['x'] + offx, tr['y'] + offy
            col = '#d8b84a' if tr['who'] == 0 else '#5aaaf0'
            if kf < 0.5:
                col = '#7a6a3a' if tr['who'] == 0 else '#355066'
            self.cv.coords(tr['id'], sx - r, sy - r, sx + r, sy + r)
            self.cv.itemconfigure(tr['id'], fill=col)
        if self.shake > 0.3:
            offx += random.uniform(-self.shake, self.shake)
            offy += random.uniform(-self.shake, self.shake)

        step = 64
        x0 = int((self.px - W // 2) // step * step)
        y0 = int((self.py - (CY - HUD)) // step * step)
        key = (x0, y0)
        if key != self.off_cache:
            self.off_cache = key
            for i, ln in enumerate(self.gv):
                sx = x0 + i * step + offx
                c.coords(ln, sx, HUD, sx, H)
            for i, ln in enumerate(self.gh):
                sy = y0 + i * step + offy
                c.coords(ln, 0, sy, W, sy)
            for x, y, r, oid in self.decor:
                sx, sy = x + offx, y + offy
                c.coords(oid, sx - r, sy - r, sx + r, sy + r)

        bnb = self.near_bld()
        if bnb:
            for b, n2 in zip(self.bld, self.bld_nm):
                if n2 == bnb:
                    c.coords(self.fhint, b[0] + b[2] / 2 + offx, b[1] - 16 + offy)
                    break
            bcd = self.bld_cd.get(bnb, 0.0)
            self.hud(self.fhint, state='normal',
                     text='F  ' + self.bld_tip(bnb) + ("\uff08%.0fs\uff09" % bcd if bcd > 0 else ''))
        else:
            self.hud(self.fhint, state='hidden')
        bkey = (round(ox0), round(oy0))
        if getattr(self, 'bkey', None) != bkey:
            self.bkey = bkey
            for x, y, bw, bh, sh, rid, rf, dr, pl, tid in self.bld:
                sx, sy = x + offx, y + offy
                ex, ey = sx + bw, sy + bh
                c.coords(sh, sx + 8, sy + 10, ex + 8, ey + 10)
                c.coords(rid, sx, sy, ex, ey)
                c.coords(rf, sx - 10, sy, sx + bw / 2, sy - 34, ex + 10, sy)
                c.coords(dr, sx + bw / 2 - 13, ey - 30, sx + bw / 2 + 13, ey)
                c.coords(pl, sx + bw / 2 - 36, ey + 6, sx + bw / 2 + 36, ey + 24)
                c.coords(tid, sx + bw / 2, ey + 15)
                lab = 'hidden' if (ey + 24 < HUD + 8 or ex < -10 or sx > W + 10) else 'normal'
                if self.bld_ls.get(tid) != lab:
                    self.bld_ls[tid] = lab
                    for it in (sh, rid, rf, dr, pl, tid):
                        c.itemconfigure(it, state=lab)
            self.draw_bound(offx, offy)
            kx, ky = self.spring_xy
            ssx, ssy = kx + offx, ky + offy
            slab = 'hidden' if (ssx > W - 320 and ssy < HUD + 186) else 'normal'
            if self.bld_ls.get('spring') != slab:
                self.bld_ls['spring'] = slab
                c.itemconfigure(self.spring[0], state=slab)
                c.itemconfigure(self.spring[1], state=slab)
            if getattr(self, 'spr_key', None) != (round(ssx), round(ssy)):
                self.spr_key = (round(ssx), round(ssy))
                c.coords(self.spring[0], ssx - 32, ssy - 32, ssx + 32, ssy + 32)
                c.coords(self.spring[1], ssx, ssy - 42)
            ppx, ppy = self.pool_xy
            c.coords(self.pool_id, ppx + offx - 170, ppy + offy - 170,
                     ppx + offx + 170, ppy + offy + 170)



        if getattr(self, 'cone_aim', None) != round(self.aim, 3):
            self.cone_aim = round(self.aim, 3)
            self.cone_upd = True
        else:
            self.cone_upd = False
        R = 160
        half = 0.60
        pts = [W // 2, CY]
        arc = []
        for i in range(21):
            a = self.aim - half + 2 * half * i / 20
            pts += [W // 2 + R * math.cos(a), CY + R * math.sin(a)]
            arc += [W // 2 + R * 0.62 * math.cos(a), CY + R * 0.62 * math.sin(a)]
        if self.cone_upd:
            c.coords(self.cone, *pts)
            c.coords(self.cone_arc, *arc)
        st = 'normal' if getattr(self, 'cone_on', True) else 'hidden'
        if getattr(self, 'cone_st', None) != st:
            self.cone_st = st
            c.itemconfigure(self.cone, state=st)
            c.itemconfigure(self.cone_arc, state=st)

        if not getattr(self, 'me_fixed', False):
            self.me_fixed = True
            c.coords(self.p_shadow, W // 2 - 16, CY + 12, W // 2 + 16, CY + 21)
            c.coords(self.p_aura, W // 2 - 22, CY - 22, W // 2 + 22, CY + 22)
            c.coords(self.p_body, W // 2 - 17, CY - 17, W // 2 + 17, CY + 17)
            c.coords(self.p_hi, W // 2 - 11, CY - 11, W // 2 - 1, CY - 1)
        if self.pet and self.pets.get(self.pet):
            gx = getattr(self, 'pet_x', self.px) + offx
            gy = getattr(self, 'pet_y', self.py) + offy
            c.coords(self.pet_id, gx - 9, gy - 9, gx + 9, gy + 9)
            c.coords(self.pet_tid, gx, gy - 20)

        tower_now = self.tower_now
        if not hasattr(self, 'pghost_bar'):
            self.pghost_bar = [c.create_rectangle(0, 0, 0, 0, fill='#22201c', outline='', tags=('game',))
                               for _ in range(6)]
            self.pghost_hpf = [c.create_rectangle(0, 0, 0, 0, fill='#5aaaf0', outline='', tags=('game',))
                               for _ in range(6)]
        if (self.peers or self.ghost_on) and not tower_now:
            self.ghost_on = bool(self.peers)
            nowt = time.time()
            vis = [(k, v) for k, v in list(self.peers.items())
                   if v['m'] == self.map_i and nowt - v['t'] < 20][:6]
            for i in range(6):
                if i < len(vis):
                    gx = vis[i][1]['x'] + offx
                    gy = vis[i][1]['y'] + offy
                    c.coords(self.pghost[i], gx - 15, gy - 15, gx + 15, gy + 15)
                    c.coords(self.pghost_t[i], gx, gy - 26)
                    pv = vis[i][1]
                    php = max(0, min(100, int(100 * pv.get('hp', 0) / max(1, pv.get('mx', 1)))))
                    bw = 24.0
                    bx = gx - bw / 2
                    c.coords(self.pghost_bar[i], bx, gy - 22, bx + bw, gy - 19)
                    c.coords(self.pghost_hpf[i], bx, gy - 22, bx + bw * php / 100.0, gy - 19)
                    dd = int(math.hypot(pv['x'] - self.px, pv['y'] - self.py) / 10)
                    tg = (str(pv.get('n', '') or "\u540c\u4fee")[:6] + " " + str(php // 10 * 10) + "% " + str(dd) + "\u4e08")
                    if self.bld_ls.get('g%d' % i) != tg:
                        self.bld_ls['g%d' % i] = tg
                        c.itemconfigure(self.pghost_t[i], text=tg)
                else:
                    c.coords(self.pghost[i], -140, -140, -140, -140)
                    c.coords(self.pghost_t[i], -140, -140)
                    c.coords(self.pghost_bar[i], -140, -140, -140, -140)
                    c.coords(self.pghost_hpf[i], -140, -140, -140, -140)
        elif self.ghost_on:
            self.ghost_on = False
            for i in range(6):
                c.coords(self.pghost[i], -140, -140, -140, -140)
                c.coords(self.pghost_t[i], -140, -140)
                c.coords(self.pghost_bar[i], -140, -140, -140, -140)
                c.coords(self.pghost_hpf[i], -140, -140, -140, -140)

        for e in self.enemies:
            sx, sy = e['x'] + offx, e['y'] + offy
            if sx < -60 or sx > W + 60 or sy < HUD + 18 or sy > H - 18 or (sx > W - 312 and sy < HUD + 176):
                for k in ('body', 'e1', 'e2', 'bb', 'b'):
                    c.coords(e[k], -120, -120, -120, -120)
                if e.get('nm'):
                    c.coords(e['nm'], -160, -160)
                continue
            hot = e['hit'] > 0
            if e.get('fl') != hot:
                e['fl'] = hot
                c.itemconfigure(e['body'], fill=('#fff6d8' if hot else e['col']))
            rr = e['r']
            epos = (round(sx), round(sy), e.get('col'))
            if e.get('epos') != epos:
                e['epos'] = epos
                c.coords(e['body'], sx - rr, sy - rr, sx + rr, sy + rr)
                c.coords(e['e1'], sx - rr * 0.6, sy - rr * 0.55, sx - rr * 0.22, sy - rr * 0.16)
                c.coords(e['e2'], sx + rr * 0.22, sy - rr * 0.55, sx + rr * 0.6, sy - rr * 0.16)
                c.coords(e['bb'], sx - rr - 6, sy - rr - 16, sx + rr + 6, sy - rr - 12)
                if e.get('nm'):
                    c.coords(e['nm'], sx, sy - rr - 24)
                e.pop('hk', None)
            hw = round(max(0.0, min(1.0, e['hp'] / e['max'])) * (rr * 2 + 12), 1)
            bh = 6 if e.get('boss') or e.get('iboss') else 4
            bv = 0 if e['hp'] >= e['max'] else 1
            if e.get('bv') != bv:
                e['bv'] = bv
                c.itemconfigure(e['bb'], state=('hidden' if bv == 0 else 'normal'))
                c.itemconfigure(e['b'], state=('hidden' if bv == 0 else 'normal'))
            bx, by = sx - rr - 6, sy - rr - 16 - (bh - 4)
            hk = (hw, round(bx), round(by), bh)
            if e.get('hk') != hk:
                e['hk'] = hk
                c.coords(e['bb'], bx, by, bx + rr * 2 + 12, by + bh)
                c.coords(e['b'], bx, by, bx + hw, by + bh)

        for it in self.items:
            sx, sy = it['x'] + offx, it['y'] + offy
            hid = sx < -60 or sx > W + 60 or sy < HUD + 6 or sy > H + 6
            if hid:
                if it.get('offs'):
                    continue
                it['offs'] = True
                c.itemconfigure(it['id'], state='hidden')
                continue
            if it.get('offs'):
                it['offs'] = False
                c.itemconfigure(it['id'], state='normal')
            near = math.hypot(it['x'] - self.px, it['y'] - self.py) <= 180
            if it.get('hl') != near:
                it['hl'] = near
                c.itemconfigure(it['id'], outline=('#f0d79b' if near else '#55504a'),
                                width=(2 if near else 1))
            pos = (round(sx), round(sy))
            if it.get('pos') == pos:
                continue
            it['pos'] = pos
            if it['kind'] == 'pill':
                c.coords(it['id'], sx - 9, sy - 9, sx + 9, sy + 9)
            else:
                c.coords(it['id'], sx, sy - 9, sx + 9, sy, sx, sy + 9, sx - 9, sy)

        for p in self.fx:
            sx, sy = p['x'] + offx, p['y'] + offy
            r = 1.5 + p['t'] * 12
            c.coords(p['id'], sx - r, sy - r, sx + r, sy + r)

        if self.dmg_flash > 0:
            w = max(1, int(7 * min(1.0, self.dmg_flash / 0.22)))
            for i, xy in enumerate(((0, HUD, W, HUD), (0, H - w, W, H - w),
                                    (0, HUD, w, H), (W - w, HUD, W, H))):
                c.coords(self.fl2[i], *xy)
        else:
            if getattr(self, 'fl2_on', True):
                self.fl2_on = False
                for it in self.fl2:
                    c.coords(it, -10, -10, -10, -10)
        if self.dmg_flash > 0:
            self.fl2_on = True

        for t in self.texts:
            if t.get('still'):
                continue
            if t.get('follow'):
                tx = W // 2 + 30 + t.get('ox', 0)
                ty = CY + t.get('oy', -40)
            else:
                tx, ty = t['x'] + offx, t['y'] + offy
            c.coords(t['id'], tx, ty)
            if t.get('sid'):
                c.coords(t['sid'], tx + 1.5, ty + 1.5)

        if self.eq_open:
            c.tag_raise('eqp')
        if self.bag_open:
            c.tag_raise('bagp')
        if self.show_season:
            c.tag_raise('seap')
        if self.show_pet:
            c.tag_raise('petp')
        if getattr(self, 'show_set', False):
            c.tag_raise('setp')
        if self.show_task:
            c.tag_raise('taskp')
        if self.show_char:
            c.tag_raise('charp')
        if self.show_appr:
            c.tag_raise('appr')
        c.tag_raise(self.t_hint)
        c.tag_raise(self.t_pills)
        self.render_hud()
        for tg in ('appr', 'taskp', 'charp', 'bagp', 'eqp', 'seap', 'petp', 'setp', 'mapi'):
            c.tag_raise(tg)
        c.tag_raise('btns')
        c.tag_raise('actb')
        if getattr(self, 'show_name', False):
            c.tag_raise('namep')
        if self.toasts:
            self.draw_toast()
        if self.chat_open:
            self.draw_chat()
            c.tag_raise('chatwin')
            c.tag_raise('chatp')

    def toggle_chat(self):
        self.chat_open = not getattr(self, 'chat_open', False)
        self.act_t = 0.0
        if self.chat_open:
            self.draw_chat()
            self.chat_box()
        else:
            self.cv.delete('chatp')
            self.cv.delete('chatwin')
            if getattr(self, 'chat_entry', None) is not None:
                try:
                    self.chat_entry.destroy()
                except Exception:
                    pass
                self.chat_entry = None

    def chat_box(self):
        if getattr(self, 'chat_entry', None) is not None:
            return
        e = tk.Entry(self.root, bg='#17140f', fg='#e8d08a', insertbackground='#e8d08a',
                     relief='flat', highlightthickness=1, highlightbackground='#6a5230',
                     font=(F, max(6, int(round(11 * self.sc)))))
        e.bind('<Return>', lambda ev: self.chat_send())
        e.bind('<Escape>', lambda ev: self.toggle_chat())
        self.chat_entry = e
        self.cv.create_window(34, H - 118, window=e, width=int(520 * self.sc),
                              height=int(24 * self.sc), anchor='w', tags=('chatwin',))
        e.focus_set()

    def draw_chat(self):
        c = self.cv
        msgs = getattr(self, 'chat_msgs', [])[-8:]
        sig = (len(msgs), msgs[-1] if msgs else None, self.chat_open)
        if getattr(self, 'chat_sig', None) == sig and c.find_withtag('chatp'):
            return
        self.chat_sig = sig
        c.delete('chatp')
        x0, y0, x1, y1 = 20, H - 340, 610, H - 96
        c.create_rectangle(x0, y0, x1, y1, fill='#0e0c09', outline='#8a6b34', width=2,
                           tags=('chatp',))
        c.create_text(x0 + 12, y0 + 16, text="\u4e16 \u754c \u804a \u5929", fill=GOLD, anchor='w',
                      font=(F, 12, 'bold'), tags=('chatp',))
        c.create_text(x1 - 10, y0 + 16, text="\u56de\u8f66\u53d1\u9001\u3000ESC \u5173\u95ed", fill=DIM, anchor='e',
                      font=(F, 9), tags=('chatp',))
        for i, (nm, tx) in enumerate(msgs):
            yy = y0 + 38 + i * 19
            c.create_text(x0 + 12, yy, text=nm[:6] + "\uff1a" + tx[:44], fill='#d6d2c8',
                          anchor='w', font=(F, 10), tags=('chatp',))
        for j, q in enumerate(("\u6c42\u7ec4\u961f", "\u6709\u4eba\u5417", "\u9547\u5b88\u5df2\u7834")):
            qx = x0 + 12 + j * 96
            qy = y0 + 186
            c.create_rectangle(qx, qy, qx + 88, qy + 22, fill='#241d13', outline='#6a5230',
                               tags=('chatp', 'chatq%d' % j))
            c.create_text(qx + 44, qy + 11, text=q, fill='#d8c68a', font=(F, 9),
                          tags=('chatp', 'chatq%d' % j))
            c.tag_bind('chatq%d' % j, '<Button-1>', lambda e, t=q: self.chat_fire(t))
        c.tag_raise('chatwin')

    def chat_fire(self, txt):
        nm = (self.pname or '\u6563\u4fee')[:8]
        self.chat_msgs.append((nm, txt))
        if len(self.chat_msgs) > 40:
            self.chat_msgs = self.chat_msgs[-40:]
        self.chat_sig = None
        self.sea_chat += 1
        self.say("[\u4e16\u754c] %s\uff1a%s" % (nm[:6], txt[:22]))
        try:
            self.outq.append((json.dumps({'n': nm, 'm': txt, 'id': getattr(self, 'pid', ''),
                                          't': int(time.time())}).encode(), CHAT_URL))
        except Exception:
            pass

    def chat_send(self):
        e = getattr(self, 'chat_entry', None)
        if e is None:
            return
        try:
            txt = e.get().strip()
        except Exception:
            txt = ''
        if not txt:
            return
        try:
            e.delete(0, 'end')
        except Exception:
            pass
        txt = txt[:60]
        nm = (self.pname or '\u6563\u4fee')[:8]
        self.chat_msgs.append((nm, txt))
        if len(self.chat_msgs) > 40:
            self.chat_msgs = self.chat_msgs[-40:]
        self.chat_sig = None
        self.say("[\u4e16\u754c] %s\uff1a%s" % (nm[:6], txt[:22]))
        self.sea_chat += 1
        try:
            self.outq.append((json.dumps({'n': nm, 'm': txt, 'id': getattr(self, 'pid', ''),
                                          't': int(time.time())}).encode(), CHAT_URL))
        except Exception:
            pass

    def wheel(self, dv):
        if getattr(self, 'bag_open', False):
            self.bag_scroll(dv)
        elif getattr(self, 'show_appr', False):
            self.appr_scroll(dv)
        elif getattr(self, 'show_synth', False):
            self.synth_scroll(dv)
        elif getattr(self, 'scene', '') == 'log':
            self.log_scroll(dv)
        elif getattr(self, 'show_season', False):
            self.sea_scroll(dv)
        elif getattr(self, 'show_folio', False):
            self.folio_scroll(dv)
        elif getattr(self, 'show_pillf', False):
            self.pillf_scroll(dv)
        elif getattr(self, 'show_keys', False):
            self.keys_scroll(dv)
        elif getattr(self, 'show_map', False) or getattr(self, 'show_info', False):
            self.mapi_scroll(dv)

    def cnum(self, key, vals, item):
        v = tuple(round(x, 1) for x in vals)
        if self.n_cache.get(key) == v:
            return
        self.n_cache[key] = v
        self.cv.coords(item, *vals)

    def hud(self, item, **kw):
        k = tuple(kw.items())
        if self.hud_cache.get(item) == k:
            return
        self.hud_cache[item] = k
        self.cv.itemconfigure(item, **kw)

    def render_hud(self):
        c = self.cv
        atk, df, mh, pr = self.st
        pw = self.power()
        self.hud(self.t_realm, text="%s \u00b7 %s \u00b7 %s\u3000\u6218\u529b %s"
                 % (self.pname, MAPS[self.map_i]['name'],
                    REALM[min(self.tier, len(REALM) - 1)], fmts(pw)))
        req = exp_req(self.tier)
        self.cnum('be', (66, 82, 66 + 240 * min(1, self.exp / req), 92), self.bar_exp)
        self.hud(self.t_exp, text='\u6218 %s / %s' % (fmtn(self.exp), fmtn(req)))
        cap = poison_cap(self.tier)
        self.cnum('bp', (476, 82, 476 + 170 * self.poison / cap, 92), self.bar_p)
        self.hud(self.bar_p, fill='#c8463c' if pr >= 0.7 else '#c89646')
        self.hud(self.t_p, text='%d / %d' % (self.poison, cap))
        self.hud(self.t_warn, text=("\u865a\u5f31 \u653b-10%% %.0fs" % self.weak) if self.weak > 0
                 else ("\u7ecf\u8109\u6de4\u5835 \u653b-15%" if pr >= 0.7 else ''))
        self.cnum('bh', (606, 32, 606 + 210 * max(0, self.hp) / mh, 46), self.bar_h)
        self.hud(self.t_h, text='%s / %s' % (fmtn(max(0, self.hp)), fmtn(mh)))
        self.hud(self.t_atk, text="\u653b %s\u3000\u9632 %s" % (fmts(atk), fmts(df)))
        gn = getattr(self, 'guest_n', 0)
        _stat = "\u51fb\u6740 %s \u00b7 \u7206\u4e39 %s \u00b7 \u670d\u4e39 %s \u00b7 \u540c\u4fee %d" % (
            fmtn(self.kills), fmtn(self.drops), fmtn(self.eaten), getattr(self, 'peer_n', 0))
        if gn > 0:
            _stat += " \u00b7 \u5feb\u7167 %d" % gn
        self.hud(self.t_stat, text=_stat)
        box_vals = {
            'pow': fmts(pw), 'yuan': fmtn(self.yuan),
            'atk': fmts(atk), 'kills': fmtn(self.kills),
            'df': fmts(df), 'drops': fmtn(self.drops),
            'mh': fmtn(mh), 'eaten': fmtn(self.eaten),
            'crit': '%d%%' % int(self.crit * 100), 'pill': str(sum(self.inv.values())),
            'drain': '%d%%' % int(self.drain * 100), 'bag': str(len(self.bag)),
            'dmg': '%d%%' % int(self.dmgk * 100),
            'eq': str(sum(1 for it in self.equip if it))
        }
        for bk, bit in self.box_value.items():
            self.hud(bit, text=box_vals[bk])
        for i, it in enumerate(self.log_items):
            s = self.log[i] if i < len(self.log) else ''
            self.hud(it, text=(s[:23] + "\u2026" if len(s) > 24 else s))
        names = [n for n in self.inv if self.inv.get(n)]
        names.sort(key=lambda n: n in ("\u5f15\u6c14\u4e39", "\u805a\u6c14\u4e39", "\u51dd\u5143\u4e39", "\u6d17\u9ad3\u4e39", "\u7834\u5883\u4e39"))
        names = names[:5]
        self.hud(self.t_pills, text="\u4e39\u5143 %s\u3000%s" % (fmtn(self.yuan),
                                                     "\u3000".join("%s\u00d7%d" % (n, self.inv[n]) for n in names)))
        if getattr(self, 'ab_ling', None):
            _lt = ("\u7075\u5149 \u672a\u89e3\u9501" if not getattr(self, 'ling_unlocked', False)
                   else ("\u7075\u5149 \u5c31\u7eea" if self.ling_on and self.ling_cd <= 0
                         else ("\u7075\u5149 %ds" % int(self.ling_cd + 0.9) if self.ling_on
                               else "\u7075\u5149 \u5df2\u5173")))
            self.hud(self.ab_ling, text=_lt)
        self.hud(self.t_inst, text=(("\u79d8\u5883 \u7b2c%d/3 \u6ce2" % min(3, self.inst['stage']))
                                    if (self.inst and self.inst['kind'] == 'dg')
                                    else ("\u901a\u5929\u5854 \u7b2c%d\u5c42" % (self.tw_floor + 1)
                                          if self.inst else '')))
        self.hud(self.t_idle, text=("\u6302\u673a\u4e2d\u3000\u6dec\u4f53+%.2f%%/5s\u3000\u4e39\u5143+%d\u3000\u4e39 %d"
                                    % (self.idle_step * 100, self.idle_yuan, self.idle_pill))
                 if self.idle else '')
        self.cnum('bc', (1030, 56, 1030 + 150 * max(0, self.combo_t) / 3.2, 64), self.bar_c)
        self.hud(self.bar_c, fill='#e8d08a' if self.combo >= 5 else '#8ac2f0')
        self.hud(self.t_combo, text=("\u8fde\u65a9 \u00d7%d" % self.combo) if self.combo >= 2 else '',
                 fill='#e8d08a' if self.combo >= 5 else '#8ac2f0')
        self.hud(self.p_aura, outline='#ffffff' if (self.inv_t > 0 and int(time.time() * 10) % 2 == 0)
                 else ('#7be0d8' if getattr(self, 'ling_cd', 0) <= 0 and self.ling_on
                       else ('#e45a50' if pr >= 0.7 else GOLD)))

    def loop(self):
        now = time.time()
        dt = min(0.06, now - self.last)
        self.last = now
        if self.scene == 'play':
            if self.paused != getattr(self, 'pause_ls', None):
                self.pause_ls = self.paused
                c = self.cv
                c.delete('pausetag')
                if self.paused:
                    c.create_rectangle(W // 2 - 200, CY - 240, W // 2 + 200, CY - 176,
                                       fill='#0e0c09', outline='#c8a04a', width=2,
                                       tags=('pausetag',))
                    c.create_text(W // 2, CY - 208, text="\u5df2\u6682\u505c\u3000\u7a7a\u683c\u7ee7\u7eed", fill='#e8d08a',
                                  font=(F, 18, 'bold'), tags=('pausetag',))
            if not self.paused and not self.show_info:
                self.update(dt)
            if self.show_info:
                c = self.cv
                c.tag_raise('mapi')
            self.save_t += dt
            if self.save_t > 8.0:
                self.save_t = 0.0
                self.save_game()
            self.render()
            if self.frame % 6 == 0:
                self.draw_gl()
            if getattr(self, 'fx_parts', None):
                self.fx_step(dt)
            if self.show_char and self.frame % 30 == 0:
                self.draw_char()
            if self.show_appr and self.frame % 30 == 0:
                self.draw_appraise()
            self.frame += 1
            if self.frame % 60 == 0 and getattr(self, 'show_info', False):
                self.mapi_counts()
            if self.frame % 300 == 0 and MAPS[self.map_i].get('season') \
                    and not self.sea_open(self.map_i):
                bad = MAPS[self.map_i]['name']
                self.inst_clear() if self.inst else None
                self.goto_map(self.map_best())
                self.say("\u8d5b\u5b63\u5df2\u6362\u3000" + bad + " \u5df2\u5173\u95ed\u3000\u5df2\u9001\u56de " + MAPS[self.map_i]['name'])
            if self.bag_open:
                sig = (len(self.bag), self.yuan, tuple(sorted(self.inv.items())))
                if getattr(self, 'bag_sig', None) != sig:
                    self.bag_sig = sig
                    self.draw_bag()
            if self.map_shot and self.frame == 400:
                self.toggle_map()
            if self.bag_shot and self.frame == 300:
                for i in range(6):
                    self.bag.append(self.make_eq((i + 1) % 5, 1, i))
                self.refresh_stats()
            if self.bag_shot and self.frame == 330:
                self.toggle_bag()
            if self.bagdetail_shot and self.frame == 300:
                self.bag = [self.make_eq((i + 1) % 5, 10 + i, i, True) for i in range(6)]
                for _it in self.bag:
                    self.roll_affix(_it)
                self.refresh_stats()
            if self.bagdetail_shot and self.frame == 330:
                self.toggle_bag()
                self.bag_detail_open(0)
            if self.lot_shot and self.frame == 300:
                self.yuan = 9999
            if self.lot_shot and self.frame == 330:
                self.toggle_lot()
                self.lot_detail_open(0)
            if self.info_shot and self.frame == 60:
                self.toggle_info()
            if self.info_shot and self.frame >= 120:
                self.snapshot('shot_mapi.png')
                self.quit()
                return
            if self.keys_shot and self.frame == 60:
                self.toggle_keys()
            if self.keys_shot and self.frame >= 120:
                self.snapshot('shot_keys.png')
                self.quit()
                return
            if self.task_shot and self.frame == 70:
                self.toggle_task()
            if self.task_shot and self.frame == 80:
                self.toast("\u4efb \u52a1 \u8fbe \u6210", "\u521d\u5165\u4ed9\u9014 \u65a9\u5996\u4e09\u5341", "\u4e39\u5143 +60")
                self.toast("\u4efb \u52a1 \u8fbe \u6210", "\u9274\u5b9d\u5341\u4ef6", "\u4e39\u5143 +150")
            if self.task_shot and self.frame >= 115:
                self.snapshot('shot_task.png')
                self.quit()
                return
            if self.pnum_shot and self.frame == 60:
                self.pnum(128, True)
                self.pnum(64, False)
            if self.pnum_shot and self.frame >= 72:
                self.snapshot('shot_pnum.png')
                self.quit()
                return
            if self.bld_shot and self.frame == 40:
                bb = self.bld[0]
                self.px = bb[0] + bb[2] / 2
                self.py = bb[1] + bb[3] + 44
                self.enemies = []
            if self.bld_shot and self.frame == 60:
                print('near', self.near_bld(), 'act', self.bld_tip(self.near_bld() or 'x'))
                self.bld_act()
            if self.stat_shot and self.frame == 50:
                self.kills = 1287
                self.drops = 642
                self.pill_get = 903
                self.mul_n = 5
                self.quench_n = 12
                self.lun = 34
                self.lun_n = 3
                self.sea_pvp = 17
                self.pvp_dead = 2
                self.sea_bld = 21
                self.idle_t = 1234.0
                self.idle_yuan = 87
                self.idle_pill = 12
                self.ling_n = 4
                self.ling_kill_n = 18
                self.ach_n = 26
                self.sea_dg_n = 3
                self.sea_tw_n = 3
                self.tw_clear_n = 12
                self.sea_dg3 = 3
                self.yuan = 18880
                self.toggle_stat()
            if self.stat_shot and self.frame >= 110:
                self.draw_stat()
                self.snapshot('shot_stat.png')
                self.quit()
                return
            if self.fol_shot and self.frame == 40:
                self.mk = {m['mob'][0]: 260 for m in MAPS[:14] if m.get('mob')}
                self.mk.update({m['boss'][0]: 22 for m in MAPS[:6] if m.get('boss')})
                self.toggle_folio()
            if self.fol_shot and self.frame >= 110:
                self.draw_folio()
                self.snapshot('shot_folio.png')
                self.quit()
                return
            if self.pillf_shot and self.frame == 50:
                self.toggle_pillf()
            if self.pillf_shot and self.frame >= 110:
                self.draw_pillf()
                self.snapshot('shot_pillf.png')
                self.quit()
                return
            if self.dg_shot and self.frame == 50:
                self.lun_n = 5
                self.tier = 50
                self.yuan = 99999
                self.toggle_dgmap()
            if self.dg_shot and self.frame >= 110:
                self.draw_dgmap()
                self.snapshot('shot_dg.png')
                self.quit()
                return
            if self.bld_shot and self.frame >= 90:
                self.snapshot('shot_bld.png')
                self.quit()
                return
            if self.appr_shot and self.frame == 50:
                self.bag = [self.make_eq(2 + i % 3, 20 + i, i % 6) for i in range(6)]
                for it in self.bag:
                    it['app'] = False
                self.yuan = 8000
                self.identify(0)
                self.appr_result = 0
                self.appr_reveal = 99
            if self.appr_shot and self.frame == 70:
                self.toggle_appraise()
            if self.appr_shot and self.frame >= 120:
                self.snapshot('shot_appr.png')
                self.quit()
                return
            if self.synth_shot and self.frame == 40:
                self.map_i = next(i for i, m in enumerate(MAPS) if m.get('func'))
                self.bag = [self.make_eq(2 + i % 3, 20 + i, i % 6) for i in range(6)]
                for it in self.bag:
                    it['app'] = True
                self.yuan = 8000
                self.synth_sel = [0, 1]
            if self.synth_shot and self.frame == 60:
                self.toggle_synth()
            if self.synth_shot and self.frame >= 115:
                self.snapshot('shot_synth.png')
                self.quit()
                return
            if self.newmap_shot and self.frame == 40:
                self.map_i = 30
                self.px, self.py = MAPS[30]['pool']
                self.enemies = []
                self.items = []
                self.texts = []
                self.build_world()
                self.refresh_stats()
                self.mark_spring(True)
            if self.newmap_shot and self.frame >= 110:
                self.snapshot('shot_newmap.png')
                self.quit()
                return
            if self.char_shot and self.frame == 60:
                self.toggle_char()
            if self.char_shot and self.frame >= 110:
                self.snapshot('shot_char.png')
                self.quit()
                return
            if self.net_test and self.frame == 200:
                print('net beats', self.net_beat, 'peers', len(self.peers))
            if self.net_test and self.frame >= 320:
                self.snapshot()
                self.quit()
                return
            if self.pause_shot and self.frame == 120:
                self.on_down(type('E', (), {'keysym': 'space'})())
                print('paused', self.paused)
            if self.pause_shot and self.frame >= 200:
                self.snapshot()
                self.quit()
                return
            if self.idle_shot and self.frame == 90:
                self.toggle_idle()
            if self.eq_shot and self.frame == 320:
                for i, q in enumerate([2, 2, 1, 3, 4, 2]):
                    if self.equip[i] is None:
                        self.equip[i] = self.make_eq(q, 1, i, True)
                self.yuan = 40
                self.refresh_stats()
            if self.eq_shot and self.frame == 330:
                self.toggle_eq()
            if self.shot and self.frame >= 600:
                self.snapshot()
                self.quit()
                return
            if self.bagdetail_shot and self.frame >= 360:
                self.snapshot('shot_bagdetail.png')
                self.quit()
                return
            if self.lot_shot and self.frame >= 360:
                self.snapshot('shot_lot.png')
                self.quit()
                return
            if self.bag_shot and self.frame >= 360:
                self.snapshot()
                self.quit()
                return
            if self.idle_shot and self.frame >= 400:
                self.snapshot()
                self.quit()
                return
            if self.eq_shot and self.frame >= 360:
                self.snapshot()
                self.quit()
                return
            if self.map_shot and self.frame >= 440:
                self.snapshot()
                self.quit()
                return
        elif self.log_shot == 1 and time.time() - self.menu_t0 > 0.8:
            self.build_log()
            self.log_shot = 2
        elif self.log_shot == 2 and time.time() - self.menu_t0 > 1.3:
            self.snapshot()
            self.quit()
            return
        elif self.menu_shot and time.time() - self.menu_t0 > 1.3:
            self.snapshot()
            self.quit()
            return
        el = (time.time() - now) * 1000.0
        self.root.after(max(1, int(16 - el)), self.loop)

    def snapshot(self, name=None):
        try:
            from PIL import ImageGrab
            self.root.lift()
            self.root.attributes('-topmost', True)
            self.root.update()
            time.sleep(0.4)
            self.root.update()
            x, y = self.root.winfo_rootx(), self.root.winfo_rooty()
            img = ImageGrab.grab(bbox=(x, y, x + W, y + H))
            if name:
                path = os.path.join(BASE, name)
            elif self.menu_shot:
                path = SHOT_PATH.replace('shot_tk', 'shot_menu')
            elif self.map_shot:
                path = SHOT_PATH.replace('shot_tk', 'shot_map')
            elif self.bag_shot:
                path = SHOT_PATH.replace('shot_tk', 'shot_bag')
            elif self.idle_shot:
                path = SHOT_PATH.replace('shot_tk', 'shot_idle')
            elif self.eq_shot:
                path = SHOT_PATH.replace('shot_tk', 'shot_eq')
            elif self.log_shot == 2:
                path = SHOT_PATH.replace('shot_tk', 'shot_log')
            else:
                path = SHOT_PATH
            img.save(path)
            print('shot', path)
        except Exception as ex:
            print('shot fail', ex)
        if self.scene == 'play':
            print('fps', round(self.frame / max(0.001, time.time() - self.t0), 1),
                  'kills', self.kills, 'drops', self.drops, 'tier', self.tier, 'combo', self.combo_max, 'inv', self.inv)
        else:
            print('menu shot ok')

    def toggle_info(self):
        self.show_info = not self.show_info
        c = self.cv
        c.delete('mapi')
        if not self.show_info:
            return
        x0, y0, w0 = 150, 100, 900
        vis = 18
        h0 = 44 + vis * 23 + 40
        self.mapi_geo = (x0, y0, w0, vis, h0)
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('mapi',))
        c.create_text(x0, y0 - 18, text="\u5730\u3000\u56fe\u3000\u8be6\u3000\u60c5", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('mapi',))
        c.create_text(x0 + w0, y0 - 18, text="K \u5173\u95ed\u3000\u6eda\u8f6e\u7ffb\u9875\u3000\u70b9\u884c\u4f20\u9001\u3000\u5171 %d \u56fe"
                      % len([k for k in range(len(MAPS)) if not MAPS[k].get('dg')]), fill=DIM, anchor='e', font=(F, 10), tags=('mapi',))
        self.mnext = c.create_text(x0 + 12, y0 + 16, text='', fill='#e8d08a',
                                   anchor='w', font=(F, 10, 'bold'), tags=('mapi',))
        c.create_text(x0 + w0 - 8, y0 + 16, text="\u53bb\u6700\u9ad8\u56fe", fill='#7fae94', anchor='e',
                      font=(F, 10, 'bold'), tags=('mapi', 'mgo2'))
        c.create_text(x0 + w0 - 96, y0 + 16, text="\u53bb\u4e0b\u4e00\u7ad9", fill='#7fae94', anchor='e',
                      font=(F, 10, 'bold'), tags=('mapi', 'mgo1'))
        c.tag_bind('mgo1', '<Button-1>', lambda e: self.map_jump(1))
        c.tag_bind('mgo2', '<Button-1>', lambda e: self.map_jump(0))
        self.mapi_off = 0
        self.mcnt = {}
        self.mcnt_txt = {}
        self.mfoot_txt = None
        self.mnext_txt = None
        self.mapi_draw()
        self.mapi_counts()
        c.tag_raise('mapi')

    def mapi_draw(self):
        c = self.cv
        c.delete('marow')
        self.mcnt_txt = {}
        self.mfoot_txt = None
        x0, y0, w0, vis, h0 = self.mapi_geo
        rows = [k for k in range(len(MAPS)) if not MAPS[k].get('dg')]
        n = len(rows)
        self.mapi_total = n
        off = max(0, min(getattr(self, 'mapi_off', 0), max(0, n - vis)))
        self.mapi_off = off
        pw = self.power()
        for k in range(vis):
            if off + k >= n:
                break
            i = rows[off + k]
            mp = MAPS[i]
            yy = y0 + 40 + k * 23
            ok = pw >= mp['req']
            here = i == self.map_i
            colr = '#e8d08a' if here else (INK if ok else '#7b6a5a')
            rid = 'mrow%d' % i
            c.create_rectangle(x0, yy - 11, x0 + w0, yy + 11,
                               fill=('#1f2a20' if here else '#141210'), outline='',
                               tags=('mapi', 'marow', rid))
            c.create_text(x0 + 12, yy, text='%2d.%s%s' % (i + 1, "\u2605" if i in self.boss_kill else '',
                                                          mp['name']),
                          fill=colr, anchor='w', font=(F, 10, 'bold'),
                          tags=('mapi', 'marow', rid))
            c.create_text(x0 + 330, yy,
                          text=("\u95e8\u69db \u63d0\u524d\u89e3\u9501" if mp.get('early') else "\u95e8\u69db " + fmtn(mp['req'])),
                          fill=colr, anchor='w',
                          font=(F, 9), tags=('mapi', 'marow', rid))
            if mp.get('pill'):
                c.create_text(x0 + 470, yy, text="\u4e13\u5c5e\u4e39 " + mp['pill'], fill='#9fb8a2',
                              anchor='w', font=(F, 9), tags=('mapi', 'marow', rid))
            oid = c.create_text(x0 + 572, yy, text='', fill='#7fae94', anchor='w',
                                font=(F, 9), tags=('mapi', 'marow', rid))
            self.mcnt[i] = oid
            if mp.get('tower'):
                lab = "\u901a\u5929\u5854"
            elif mp.get('func'):
                lab = "\u529f\u80fd\u56fe"
            elif mp.get('season'):
                lab = "\u9650\u5b9a " + ("\u5f00\u653e" if self.sea_open(i) else "\u5173\u95ed")
            elif here:
                lab = "\u5f53\u524d\u6240\u5728"
            elif mp.get('early'):
                lab = "\u63d0\u524d\u89e3\u9501"
            else:
                lab = "\u53ef\u8fdb\u5165" if ok else "\u6218\u529b\u4e0d\u8db3"
            c.create_text(x0 + 700, yy, text=lab, fill=colr, anchor='w', font=(F, 9),
                          tags=('mapi', 'marow', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, kk=i: self.goto_map(kk))
        c.create_rectangle(x0 + w0 - 16, y0 + 20, x0 + w0 - 8, y0 + h0 - 40,
                           fill='#1a1610', outline='#3a2f1c', tags=('mapi', 'marow'))
        frac = vis / float(max(vis, n))
        bh = max(24, int((h0 - 60) * frac))
        by = y0 + 20 + int((h0 - 60 - bh) * (off / float(max(1, n - vis))))
        c.create_rectangle(x0 + w0 - 16, by, x0 + w0 - 8, by + bh,
                           fill='#8a6b34', outline='', tags=('mapi', 'marow'))
        self.mfoot = c.create_text(x0 + 12, y0 + h0 - 22,
                                   text="\u7b2c %d - %d \u56fe\u3000\u6218\u529b %s\u3000\u4eca\u65e5\u60ac\u8d4f %d \u56fe"
                                   % (off + 1, min(n, off + vis), fmtn(pw), len(self.bdn)),
                                   fill='#c8b478', anchor='w', font=(F, 10),
                                   tags=('mapi', 'marow'))
        c.create_text(x0 + w0 - 60, y0 + h0 - 22, text="\u4e0a\u7ffb", fill='#c8b478', anchor='w',
                      font=(F, 9), tags=('mapi', 'marow', 'mup'))
        c.create_text(x0 + w0 - 16, y0 + h0 - 22, text="\u4e0b\u7ffb", fill='#c8b478', anchor='e',
                      font=(F, 9), tags=('mapi', 'marow', 'mdn'))
        c.tag_bind('mup', '<Button-1>', lambda e: self.mapi_scroll(-3))
        c.tag_bind('mdn', '<Button-1>', lambda e: self.mapi_scroll(3))
        self.mapi_counts()
        c.tag_raise('mapi')

    def map_online_txt(self):
        oid = getattr(self, 'm_ont', None)
        if not oid:
            return
        mon = len([e for e in self.enemies if not e.get('boss')])
        t = "\u5728\u7ebf %d \u4eba\u3000\u4e16\u754c %d \u4eba\u3000\u6218\u529b %s\u3000\u65e5\u60ac\u8d4f %d \u56fe\u3000\u5996\u517d %d/25" % (
            self.map_online(self.map_i), self.map_world_n(), fmtn(self.power()),
            len(self.bdn), mon)
        if t != getattr(self, 'm_ont_txt', None):
            self.m_ont_txt = t
            try:
                self.cv.itemconfigure(oid, text=t)
            except Exception:
                pass

    def map_online(self, i):
        cut = time.time() - 25
        n = 0
        for v in list(getattr(self, 'peers', {}).values()):
            if v.get('t', 0) >= cut and v.get('m') == i:
                n += 1
        if i == self.map_i:
            n += 1
        for st in getattr(self, 'ai_bot', []):
            if st.get('map') == i:
                n += 1
        return n

    def map_world_n(self):
        me, pe, ai = self.world_split()
        return me + pe + ai

    def world_split(self):
        cut = time.time() - 25
        pe = 0
        for v in list(getattr(self, 'peers', {}).values()):
            if v.get('t', 0) >= cut:
                pe += 1
        return 1, pe, len(getattr(self, 'ai_bot', []))

    def map_split(self, i):
        cut = time.time() - 25
        pe = 0
        for v in list(getattr(self, 'peers', {}).values()):
            if v.get('t', 0) >= cut and v.get('m') == i:
                pe += 1
        ai = sum(1 for st in getattr(self, 'ai_bot', []) if st.get('map') == i)
        return (1 if i == self.map_i else 0), pe, ai

    def map_best(self):
        pw = self.power()
        lun = self.lun_n
        best = 0
        for i in range(len(MAPS)):
            m = MAPS[i]
            if m.get('dg') or m.get('func') or m.get('tower'):
                continue
            if m.get('season') and not self.sea_open(i):
                continue
            if pw >= m['req'] and lun >= m.get('lun_req', 0):
                best = i
        return best

    def map_next_i(self):
        pw = self.power()
        lun = self.lun_n
        for i in range(len(MAPS)):
            m = MAPS[i]
            if m.get('dg') or m.get('func') or m.get('tower'):
                continue
            if m.get('season') and not self.sea_open(i):
                continue
            if pw < m['req'] or lun < m.get('lun_req', 0):
                if lun < m.get('lun_req', 0) or pw < m['req']:
                    return i
        return -1

    def map_jump(self, which):
        i = self.map_best() if not which else self.map_next_i()
        if i < 0 or i >= len(MAPS):
            self.say("\u5df2\u7ecf\u6ca1\u6709\u4e0b\u4e00\u5f20\u53ef\u8fdb\u7684\u56fe\u4e86")
            return
        if i == self.map_i:
            self.say("\u4f60\u5df2\u7ecf\u5728 " + MAPS[i]['name'] + " \u4e86")
            return
        self.goto_map(i)

    def map_next(self):
        pw = self.power()
        lun = self.lun_n
        if lun >= LUN_MAX and pw >= MAPS[len(MAPS) - 1]['req']:
            return "\u8f6e\u56de\u5df2\u81f3\u4e0a\u9650 %d \u6b21\u3000\u4e0d\u53ef\u518d\u8f6e\u56de" % LUN_MAX
        for i in range(len(MAPS)):
            m = MAPS[i]
            if m.get('dg') or m.get('func') or m.get('tower'):
                continue
            if m.get('season') and not self.sea_open(i):
                continue
            if m.get('lun_req', 0) and lun < m['lun_req']:
                return "\u4e0b\u4e00\u7ad9 %s\u3000\u9700\u8f6e\u56de %d \u6b21\u3000\u5f53\u524d %d \u6b21" % (m['name'], m['lun_req'], lun)
            if pw < m['req']:
                return "\u4e0b\u4e00\u7ad9 %s\u3000\u9700\u6218\u529b %s\u3000\u8fd8\u5dee %s" % (m['name'], fmtn(m['req']),
                                                         fmtn(max(0, m['req'] - pw)))
        if pw < self.lun_pow:
            return "\u5168\u56fe\u5df2\u5f00\u3000\u8f6e\u56de\u9700\u6218\u529b %s\u3000\u8fd8\u5dee %s\u3000\u7b2c %d/%d \u6b21" % (fmtn(self.lun_pow),
                                                         fmtn(max(0, self.lun_pow - pw)), self.lun_n + 1, LUN_MAX)
        return "\u5168\u56fe\u5df2\u5f00\u3000\u6218\u529b\u591f\u8f6e\u56de\u3000\u53bb\u8f6e\u56de\u53f0\u518d\u4e0a\u4e00\u9636"

    def mapi_counts(self):
        if not getattr(self, 'show_info', False):
            return
        ids = getattr(self, 'mcnt', None)
        if not ids:
            return
        c = self.cv
        for i, oid in ids.items():
            try:
                me, pe, ai = self.map_split(i)
                txt = "\u5728\u7ebf %d \u4eba" % (me + pe + ai)
                if self.mcnt_txt.get(i) != txt:
                    c.itemconfigure(oid, text=txt)
                    self.mcnt_txt[i] = txt
            except Exception:
                return
        fid = getattr(self, 'mfoot', None)
        if fid:
            try:
                total = getattr(self, 'mapi_total', len(ids))
                vis = self.mapi_geo[3] if getattr(self, 'mapi_geo', None) else len(ids)
                end = min(total, self.mapi_off + vis)
                _, pe, ai = self.world_split()
                txt = "\u7b2c %d - %d \u56fe\u3000\u6218\u529b %s\u3000\u5728\u7ebf %d \u4eba\u3000\u540c\u4fee%d\u3000\u6563\u4fee%d\u3000\u60ac\u8d4f %d \u56fe" % (
                    self.mapi_off + 1, end, fmtn(self.power()), self.map_world_n(), pe, ai, len(self.bdn))
                if self.mfoot_txt != txt:
                    c.itemconfigure(fid, text=txt)
                    self.mfoot_txt = txt
            except Exception:
                pass
        nid = getattr(self, 'mnext', None)
        if nid:
            try:
                txt = self.map_next()
                if self.mnext_txt != txt:
                    c.itemconfigure(nid, text=txt)
                    self.mnext_txt = txt
            except Exception:
                pass

    def mapi_scroll(self, dv):
        if not self.show_info:
            return
        self.mapi_off = max(0, getattr(self, 'mapi_off', 0) + dv)
        self.mapi_draw()
        self.mapi_counts()

    def toggle_dgmap(self):
        self.show_dg = not getattr(self, 'show_dg', False)
        self.draw_dgmap()

    def dg_go(self, i):
        self.goto_map(i)
        self.show_dg = False
        self.draw_dgmap()

    def draw_dgmap(self):
        c = self.cv
        c.delete('dgp')
        if not getattr(self, 'show_dg', False):
            return
        dl = [i for i, m in enumerate(MAPS) if m.get('dg')]
        x0, y0, w0 = 250, 120, 700
        h0 = 128 + 46 * len(dl)
        c.create_rectangle(x0 - 10, y0 - 40, x0 + w0 + 10, y0 + h0, fill='#0d0b08',
                           outline='#8a6b34', width=2, tags=('dgp',))
        c.create_text(x0, y0 - 22, text="\u6d1e \u5929 \u526f \u672c", fill=GOLD, anchor='w',
                      font=(F, 14, 'bold'), tags=('dgp',))
        c.create_text(x0 + w0, y0 - 22, text="ESC \u5173\u95ed\u3000\u9020\u5316\u4e39\u53ea\u5728\u6b64\u4ea7\u51fa", fill=DIM,
                      anchor='e', font=(F, 10), tags=('dgp',))
        c.create_text(x0, y0 + 6, text="\u526f\u672c\u5355\u5217\u4e00\u9875\uff0c\u4e0d\u6df7\u8fdb\u5730\u56fe\u5217\u8868\uff1b\u654c\u4eba\u4e0e\u6389\u843d\u6309\u672c\u5c42\u7b49\u7ea7\u7ed3\u7b97",
                      fill='#9a9284', anchor='w', font=(F, 9), tags=('dgp',))
        for k, i in enumerate(dl):
            m = MAPS[i]
            yy = y0 + 34 + k * 46
            need = []
            if m.get('lun_req'):
                need.append("\u8f6e\u56de %d \u6b21" % m['lun_req'])
            if m.get('tier_need'):
                need.append("\u5883\u754c %d \u5c42" % m['tier_need'])
            if not need:
                need.append("\u65e0\u6761\u4ef6")
            ok = (self.power() >= m['req'] and self.lun_n >= m.get('lun_req', 0)
                  and self.tier >= m.get('tier_need', 1) - 1)
            c.create_rectangle(x0, yy, x0 + w0, yy + 38, fill=('#1c2a1c' if ok else '#141210'),
                               outline='#3a2f1c', tags=('dgp',))
            c.create_text(x0 + 12, yy + 9, text=m['name'], fill=('#e8d08a' if ok else '#8a7a68'),
                          anchor='w', font=(F, 11, 'bold'), tags=('dgp',))
            c.create_text(x0 + 12, yy + 26, text="\u95e8\u69db %s\u3000%s\u3000\u6389\u843d %s"
                          % (fmtn(m['req']), "\u3001".join(need),
                             "\u3001".join(m.get('pills') or [m.get('pill') or "\u666e\u901a"])),
                          fill=('#9fb8a2' if ok else '#7b6a5a'), anchor='w', font=(F, 9),
                          tags=('dgp',))
            rid = 'dgb%d' % k
            c.create_rectangle(x0 + w0 - 96, yy + 7, x0 + w0 - 12, yy + 31,
                               fill=('#2a3a22' if ok else '#221b14'),
                               outline=('#6a8a52' if ok else '#4a3a22'), tags=('dgp', rid))
            c.create_text(x0 + w0 - 54, yy + 19, text="\u8fdb\u5165" if ok else "\u672a\u5f00\u542f",
                          fill=('#cfe8b0' if ok else '#8a7a68'), font=(F, 10), tags=('dgp', rid))
            if ok:
                c.tag_bind(rid, '<Button-1>', lambda e, kk=i: self.dg_go(kk))

    def toggle_rank(self):
        self.show_rank = not self.show_rank
        self.cv.delete('rankp')
        if not self.show_rank:
            return
        self.rank_push()
        self.rank_pull_bg()

    def play_ping(self):
        try:
            body = json.dumps({'id': getattr(self, 'sv_key', 'x')[:16],
                               'v': VER}).encode()
            urllib.request.urlopen(urllib.request.Request(
                PLAY_URL, data=body, method='PUT',
                headers={'User-Agent': 'curl/8.0', 'Content-Type': 'application/json'}),
                timeout=6).read()
        except Exception:
            pass

    def rank_push(self):
        threading.Thread(target=self._rank_push_net, daemon=True).start()

    def _rank_push_net(self):
        try:
            body = json.dumps({'n': (getattr(self, 'pname', '') or "\u65e0\u540d")[:12], 'lun': int(self.lun),
                               't': int(self.tier + 1), 's': int(self.sea_no or 0)}).encode()
            urllib.request.urlopen(urllib.request.Request(
                RANK_URL, data=body, method='PUT',
                headers={'User-Agent': 'curl/8.0', 'Content-Type': 'application/json'}),
                timeout=6).read()
        except Exception:
            pass

    def rank_pull_bg(self):
        self.rank_loading = True
        self.draw_rank()
        def work():
            try:
                self.rank_pull()
            finally:
                self.rank_loading = False
                try:
                    self.root.after(0, self.draw_rank)
                except Exception:
                    pass
        threading.Thread(target=work, daemon=True).start()

    def rank_pull(self):
        rows = {}
        try:
            raw = urllib.request.urlopen(urllib.request.Request(
                RANK_URL + '/json?poll=1&since=72h', headers=HDR),
                timeout=8).read().decode('utf-8', 'ignore')
        except Exception:
            self.rank_rows = []
            return []
        for ln in raw.splitlines():
            try:
                d = json.loads(json.loads(ln).get('message') or '{}')
            except Exception:
                continue
            n = str(d.get('n') or "\u65e0\u540d")[:12]
            lun = max(0, int(d.get('lun', 0) or 0))
            old = rows.get(n)
            if old is None or lun >= old['lun']:
                rows[n] = {'n': n, 'lun': lun,
                           't': max(1, int(d.get('t', 1) or 1)), 's': int(d.get('s', 0) or 0)}
        out = sorted(rows.values(), key=lambda r: (-r['lun'], -r['t']))[:10]
        self.rank_rows = out
        if any(r['n'] == (getattr(self, 'pname', '') or "\u65e0\u540d")[:12] for r in out):
            self.sea_rk = 1
        return out

    def draw_rank(self):
        c = self.cv
        c.delete('rankp')
        if not getattr(self, 'show_rank', False):
            return
        x0, y0, w0 = 300, 130, 600
        n = max(1, len(self.rank_rows))
        h0 = 92 + 26 * n
        c.create_rectangle(x0 - 10, y0 - 36, x0 + w0 + 10, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('rankp',))
        c.create_text(x0, y0 - 16, text="\u8f6e \u56de \u699c \u00b7 \u524d \u5341", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('rankp',))
        c.create_text(x0 + w0, y0 - 16, text="ESC \u5173\u95ed", fill=DIM, anchor='e',
                      font=(F, 10), tags=('rankp',))
        c.create_text(x0, y0 + 14, text="\u540d\u6b21", fill='#d0a878', anchor='w', font=(F, 10), tags=('rankp',))
        c.create_text(x0 + 70, y0 + 14, text="\u9053\u53f7", fill='#d0a878', anchor='w', font=(F, 10), tags=('rankp',))
        c.create_text(x0 + 300, y0 + 14, text="\u8f6e\u56de\u70b9", fill='#d0a878', anchor='w', font=(F, 10), tags=('rankp',))
        c.create_text(x0 + 400, y0 + 14, text="\u5883\u754c", fill='#d0a878', anchor='w', font=(F, 10), tags=('rankp',))
        c.create_text(x0 + 500, y0 + 14, text="\u8d5b\u5b63", fill='#d0a878', anchor='w', font=(F, 10), tags=('rankp',))
        if getattr(self, 'rank_loading', False):
            c.create_text(x0 + 4, y0 + 44, text="\u4e91\u7aef\u699c\u5355\u52a0\u8f7d\u4e2d\u2026",
                          fill=DIM, anchor='w', font=(F, 10), tags=('rankp',))
        elif not self.rank_rows:
            c.create_text(x0 + 4, y0 + 44, text="\u699c\u4e0a\u6682\u65e0\u8bb0\u5f55\u3000\u5f53\u524d\u8f6e\u56de %d \u70b9\uff0c\u53bb\u8f6e\u56de\u53f0\u5237\u8d77\u6765"
                          % self.lun, fill=DIM, anchor='w', font=(F, 10), tags=('rankp',))
        me = (getattr(self, 'pname', '') or "\u65e0\u540d")[:12]
        for i, r in enumerate(self.rank_rows):
            yy = y0 + 44 + i * 26
            col = GOLD if r['n'] == me else INK
            c.create_text(x0, yy, text=str(i + 1), fill=col, anchor='w', font=(F, 10), tags=('rankp',))
            c.create_text(x0 + 70, yy, text=r['n'], fill=col, anchor='w', font=(F, 10), tags=('rankp',))
            c.create_text(x0 + 300, yy, text=str(r['lun']), fill=col, anchor='w', font=(F, 10), tags=('rankp',))
            c.create_text(x0 + 400, yy, text="\u7b2c%d\u5c42" % r['t'], fill=col, anchor='w', font=(F, 10), tags=('rankp',))
            c.create_text(x0 + 500, yy, text="\u7b2c%d\u5b63" % (r['s'] or 1), fill=col, anchor='w', font=(F, 10), tags=('rankp',))
        by = y0 + h0 - 26
        c.create_rectangle(x0, by, x0 + 110, by + 20, fill='#221b10', outline='#8a6b34', tags=('rankp', 'rku'))
        c.create_text(x0 + 55, by + 10, text="\u5237\u65b0\u699c\u5355", fill='#e8dcb8', font=(F, 10), tags=('rankp', 'rku'))
        c.tag_bind('rku', '<Button-1>', lambda e: self.rank_pull_bg())
        c.create_text(x0 + 130, by + 10, text="\u699c\u6309\u8f6e\u56de\u70b9\u6570\u6392\uff0c\u4e0d\u6bd4\u88c5\u5907", fill=DIM, anchor='w',
                      font=(F, 9), tags=('rankp',))

    def _dur(self, sec):
        sec = int(max(0, sec))
        h = sec // 3600
        m = sec // 60 % 60
        if h:
            return "%d \u65f6 %d \u5206" % (h, m)
        return "%d \u5206 %d \u79d2" % (m, sec % 60)

    def toggle_stat(self):
        self.show_stat = not getattr(self, 'show_stat', False)
        self.draw_stat()

    def draw_stat(self):
        c = self.cv
        c.delete('statp')
        if not getattr(self, 'show_stat', False):
            return
        rows = [
            ("\u51fb\u6740\u5996\u517d", fmtn(self.kills)),
            ("\u6700\u9ad8\u8fde\u65a9", str(getattr(self, 'combo_max', 0))),
            ("\u4e94\u8fde\u65a9\u573a\u6b21", str(getattr(self, 'combo_win', 0))),
            ("\u8fde\u65a9\u589e\u76ca", '%d%%' % min(60, self.combo * 3)),
            ("\u6389\u843d\u4e39\u836f", fmtn(self.drops)),
            ("\u670d\u4e39\u603b\u6570", fmtn(self.pill_get)),
            ("\u500d\u7387\u4e39", str(self.mul_n)),
            ("\u62bd\u5956\u6b21\u6570", str(getattr(self, 'sea_lot', 0))),
            ("\u6d3b\u52a8\u53c2\u4e0e", str(self.lot_n)),
            ("\u6dec\u4f53\u6b21\u6570", str(self.quench_n)),
            ("\u8f6e\u56de\u6b21\u6570", "%d / %d" % (self.lun_n, LUN_MAX)),
            ("\u8f6e\u56de\u70b9", fmtn(self.lun)),
            ("PVP \u51fa\u624b", str(self.sea_pvp)),
            ("PVP \u51fb\u6740", str(self.pvp_kill)),
                ("PVP \u8fde\u80dc/\u6700\u9ad8", str(getattr(self, 'pvp_streak', 0)) + " / " + str(getattr(self, 'pvp_best', 0))),
            ("\u88ab\u51fb\u5012", str(self.pvp_dead)),
            ("\u574a\u5e02\u4e92\u52a8", str(self.sea_bld)),
            ("\u5728\u7ebf\u65f6\u957f", self._dur(time.time() - self.t0)),
            ("\u6302\u673a\u65f6\u957f", self._dur(getattr(self, 'idle_t', 0))),
            ("\u6302\u673a\u4e39\u5143", fmtn(getattr(self, 'idle_yuan', 0))),
            ("\u6302\u673a\u4e39\u836f", str(getattr(self, 'idle_pill', 0))),
            ("\u7075\u5149\u5f00\u542f", str(getattr(self, 'ling_n', 0))),
            ("\u7075\u5149\u65a9\u5996", str(getattr(self, 'ling_kill_n', 0))),
            ("\u7075\u5ba0\u6536\u5f55", "%d/%d" % (len(self.pets), len(PETS))),
            ("\u7075\u5ba0\u6700\u9ad8\u7b49\u7ea7", str(max(self.pets.values()) if self.pets else 0)),
            ("\u79d8\u5883\u901a\u5173", fmtn(self.dg_clear)),
            ("\u51fa\u6218\u7075\u5ba0", self.pet or "\u672a\u51fa\u6218"),
            ("\u6210\u5c31\u7d2f\u8ba1", str(getattr(self, 'ach_n', 0))),
            ("\u8d5b\u5b63\u6210\u5c31", "%d/%d" % (len(self.sea_claim), len(SEA_ACH))),
            ("\u8d5b\u5b63\u672a\u9886\u6210\u5c31", str(getattr(self, 'sea_pending', 0))),
            ("\u4e39\u5143", fmtn(self.yuan)),
        ]
        x0, y0, w0 = 400, 128, 400
        h0 = 64 + 28 * len(rows)
        c.create_rectangle(x0 - 12, y0 - 30, x0 + w0 + 12, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('statp',))
        c.create_text(x0, y0 - 12, text="\u5386 \u7ec3 \u6218 \u7ee9", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('statp',))
        c.create_text(x0 + w0, y0 - 12, text="ESC \u5173\u95ed", fill=DIM, anchor='e',
                      font=(F, 10), tags=('statp',))
        yy = y0 + 18
        for lab, val in rows:
            c.create_text(x0 + 8, yy, text=lab, fill='#d0a878', anchor='w', font=(F, 10),
                           tags=('statp',))
            c.create_text(x0 + w0 - 8, yy, text=val, fill=INK, anchor='e', font=(F, 10),
                          tags=('statp',))
            yy += 28

    def toggle_season(self):
        self.show_season = not self.show_season
        self.sea_off = getattr(self, 'sea_off', 0)
        self.draw_season()

    def draw_season(self):
        c = self.cv
        c.delete('seap')
        if not self.show_season:
            return
        self.sea_tick()
        x0, y0, w0, h0 = 250, 96, 700, 506
        vis = 14
        n = len(SEA_ACH)
        claimed = set(self.sea_claim)
        near = None
        for i, (nm2, need, key, _kind) in enumerate(SEA_ACH):
            if i in claimed:
                continue
            have = min(need, getattr(self, key, 0))
            if have >= need:
                continue
            ratio = have / need
            if near is None or ratio > near[0]:
                near = (ratio, have, need, nm2)
        near_txt = '' if near is None else ('\u3000\u6700\u8FD1\u672A\u9886\uFF1A%s %d/%d' % (near[3], near[1], near[2]))
        self.sea_off = max(0, min(max(0, n - vis), getattr(self, 'sea_off', 0)))
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('seap',))
        c.create_text(x0, y0 - 18, text="\u8d5b \u5b63 \u00b7 \u7b2c%d\u8d5b\u5b63 %s" % (self.sea_no or 1, self.sea_nm),
                      fill=GOLD, anchor='w', font=(F, 13, 'bold'), tags=('seap',))
        c.create_text(x0 + w0, y0 - 18, text="N \u5173\u95ed", fill=DIM, anchor='e',
                      font=(F, 10), tags=('seap',))
        c.create_text(x0, y0 + 6, text="\u5269\u4f59 %d \u5929\u3000\u8d5b\u5b63\u70b9\u6570 %d\u3000\u5168\u5c5e\u6027 +%d%%\u3000\u6210\u5c31 %d/%d\u3000\u5f85\u9886 %d"
                      % (self.sea_days, self.sea, int(self.sea_buff * 100), len(self.sea_claim), n, getattr(self, 'sea_pending', 0)),
                      fill=INK, anchor='w', font=(F, 11), tags=('seap',))
        c.create_text(x0, y0 + 30, text="\u8d5b\u5b63\u6d3b\u52a8\uff1a\u70bc\u4f53\u5b63\u3000\u670d\u4e39\u6536\u76ca \u00d7%.1f\u3000\u6597\u6cd5\u6389\u843d \u00d7%.1f\u3000\u9650\u5b9a\u56fe\u6389\u843d\u7ffb\u500d"
                      % (getattr(self, 'sea_pill', 1.2), self.sea_mul), fill='#d8c68a',
                      anchor='w', font=(F, 10), tags=('seap',))
        c.create_text(x0, y0 + 52, text='\u8D5B\u5B63\u9650\u5B9A\u5730\u56FE\uFF1A\u6362\u5B63\u8F6E\u6362\uFF0C\u9501\u5B9A\u540E\u4E0D\u53EF\u5165%s' % near_txt,
                      fill='#c8b478', anchor='w', font=(F, 9), tags=('seap',))
        c.create_text(x0, y0 + 76, text="\u8d5b\u5b63\u6210\u5c31\uff08\u8fbe\u6210\u5373\u81ea\u52a8\u53d1\u653e\uff09\u3000\u6eda\u8f6e / \u53f3\u4fa7\u7bad\u5934\u7ffb\u9875",
                      fill='#d0a878', anchor='w', font=(F, 11, 'bold'), tags=('seap',))
        for k in range(vis):
            i = self.sea_off + k
            if i >= n:
                break
            nm, need, key, kind = SEA_ACH[i]
            yy = y0 + 104 + k * 27
            have = getattr(self, key, 0)
            done = i in claimed
            col = '#7fae94' if done else (INK if have >= need else '#8a8070')
            c.create_text(x0 + 6, yy, text=nm, fill=col, anchor='w', font=(F, 11), tags=('seap',))
            c.create_text(x0 + 220, yy, text='%d / %d' % (min(have, need), need), fill=col,
                          anchor='w', font=(F, 10), tags=('seap',))
            c.create_text(x0 + 336, yy, text=("%s \u00d7%d" % (kind[1], kind[2])) if kind[0] == 'pill'
                          else ("\u4e39\u5143 +%d" % kind[1]), fill=DIM, anchor='w', font=(F, 10),
                          tags=('seap',))
            c.create_text(x0 + w0 - 66, yy, text=("\u5df2\u9886\u53d6" if done else ("\u53ef\u9886\u53d6" if have >= need else "\u8fdb\u884c\u4e2d")),
                          fill=col, anchor='e', font=(F, 10), tags=('seap',))
        c.create_text(x0 + 6, y0 + h0 - 26, text="\u7b2c %d - %d \u6761\u3000\u5171 %d \u6761"
                      % (self.sea_off + 1, min(n, self.sea_off + vis), n),
                      fill='#8a8070', anchor='w', font=(F, 9), tags=('seap', 'seapn'))
        c.create_text(x0 + w0 - 12, y0 + h0 - 26, text="\u6bcf 100 \u8d5b\u5b63\u70b9\u6570\u5168\u5c5e\u6027 +1%%\uff08\u4e0a\u9650 +50%%\uff09",
                      fill='#6e6a62', anchor='e', font=(F, 9), tags=('seap',))
        for k, (lb, dv) in enumerate((("\u25b2", -4), ("\u25bc", 4))):
            yy = y0 + 100 + k * 26
            c.create_rectangle(x0 + w0 - 26, yy, x0 + w0 - 6, yy + 22, fill='#241d13',
                               outline='#6a5230', tags=('seap', 'seab%d' % k))
            c.create_text(x0 + w0 - 16, yy + 11, text=lb, fill='#d8c68a', font=(F, 10),
                          tags=('seap', 'seab%d' % k))
            c.tag_bind('seab%d' % k, '<Button-1>', lambda e, d=dv: self.sea_scroll(d))
        c.tag_raise('seap')

    def sea_scroll(self, dv):
        n = len(SEA_ACH)
        vis = 14
        self.sea_off = max(0, min(max(0, n - vis), getattr(self, 'sea_off', 0) + dv))
        if self.show_season:
            self.draw_season()

    def draw_pet(self):
        c = self.cv
        c.delete('petp')
        if not getattr(self, 'show_pet', False):
            return
        x0, y0, w0 = 150, 128, 900
        per_c = 7
        rows = (len(PETS) + 1) // 2
        h0 = 48 + rows * 58 + 26
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('petp',))
        c.create_text(x0, y0 - 18, text="\u7075 \u5ba0 \u3000 %d / %d\u3000\u603b\u7b49\u7ea7 %d" % (len(self.pets), len(PETS), sum(self.pets.values())),
                      fill=GOLD, anchor='w', font=(F, 13, 'bold'), tags=('petp',))
        c.create_text(x0 + w0, y0 - 18, text="P \u5173\u95ed\u3000\u70b9\u884c\u51fa\u6218\u3000\u70b9\u53f3\u4fa7\u5347\u7ea7", fill=DIM,
                      anchor='e', font=(F, 10), tags=('petp',))
        c.create_text(x0, y0 + 8, text="\u4e39\u5143 %s\u3000\u7075\u5ba0\u4f1a\u81ea\u5df1\u6251\u5411\u6700\u8fd1\u7684\u5996\u7269\u6495\u54ac" % fmtn(self.yuan),
                      fill=INK, anchor='w', font=(F, 11), tags=('petp',))
        dm = {'crit': "\u66b4\u51fb", 'hp': "\u6c14\u8840", 'atk': "\u653b\u51fb", 'df': "\u9632\u5fa1",
              'drain': "\u5438\u8840", 'dmg': "\u4f24\u5bb3"}
        cw = 440
        for i, (nm, col, key, per) in enumerate(PETS):
            cx = x0 + (i // per_c) * cw
            yy = y0 + 32 + (i % per_c) * 58
            lv = self.pets.get(nm, 0)
            rid = 'ptr%d' % i
            c.create_rectangle(cx, yy, cx + cw - 100, yy + 50,
                               fill=('#1f2a20' if self.pet == nm else '#141210'), outline='',
                               tags=('petp', rid))
            c.create_text(cx + 10, yy + 15, text=nm, fill=col if lv else '#5e5a54',
                          anchor='w', font=(F, 12, 'bold'), tags=('petp', rid))
            c.create_text(cx + 74, yy + 15, text=('Lv %d' % lv) if lv else "\u672a\u6536\u670d", fill=INK,
                          anchor='w', font=(F, 10), tags=('petp', rid))
            _sk = PET_SKILL.get(nm)
            if _sk:
                c.create_text(cx + 132, yy + 15, text="\u6280\u00b7%s" % _sk[0], fill=('#c8b478' if lv else '#4e4a42'),
                              anchor='w', font=(F, 9), tags=('petp', rid))
            b = min(0.6, per * max(1, lv))
            c.create_text(cx + 10, yy + 35, text='%s +%d%%%s' % (dm.get(key, "\u589e\u76ca"),
                                                                 int(b * 100),
                                                                 "\u3000\u51fa\u6218\u4e2d" if self.pet == nm else ''),
                          fill=DIM, anchor='w', font=(F, 9), tags=('petp', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, i=i: self.pet_activate(i))
            ur = 'pup%d' % i
            c.create_rectangle(cx + cw - 92, yy + 8, cx + cw - 8, yy + 42,
                               fill='#241d13', outline='#8a6b34', tags=('petp', ur))
            cost = 12 + lv * 8
            c.create_text(cx + cw - 50, yy + 25,
                          text=(("\u6ee1\u7ea7" if lv >= 20 else "\u5347\u7ea7 %d" % cost) if lv else "\u2014"),
                          fill=(INK if lv else '#5e5a54'), font=(F, 10), tags=('petp', ur))
            c.tag_bind(ur, '<Button-1>', lambda e, i=i: self.pet_up(i))
        c.create_text(x0, y0 + h0 - 14, text="\u7075\u5ba0\u6765\u81ea\u79d8\u5883\u901a\u5173\u3001\u901a\u5929\u5854\u6bcf 5 \u5c42\u4e0e BOSS \u6389\u843d",
                      fill='#6e6a62', anchor='w', font=(F, 9), tags=('petp',))
        _s2 = PET_SKILL.get(self.pet) if self.pet else None
        c.create_text(x0, y0 + h0 - 8, text=("\u51fa\u6218\u6280\u80fd\uff1a%s\u3000%s" % (_s2[0], _s2[4])) if _s2
                      else "\u6536\u670d\u7075\u5ba0\u540e\u70b9\u884c\u51fa\u6218\uff0c\u6bcf\u53ea\u7075\u5ba0\u90fd\u5e26\u4e00\u4e2a\u72ec\u95e8\u6280\u80fd",
                      fill='#8f8a7e', anchor='w', font=(F, 9), tags=('petp',))
        c.tag_raise('petp')

    def toggle_pet(self):
        self.show_pet = not self.show_pet
        self.cv.delete('petp')
        self.draw_pet()

    def pet_activate(self, i):
        nm = PETS[i][0]
        if nm not in self.pets:
            self.say("\u672a\u6536\u670d " + nm)
            return
        self.pet = nm
        self.cv.itemconfigure(self.pet_id, fill=PETS[i][1], state='normal')
        self.cv.itemconfigure(self.pet_tid, text=nm, fill=PETS[i][1], state='normal')
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        self.say("\u7075\u5ba0\u51fa\u6218\uff1a" + nm)
        self.save_game()
        self.draw_pet()

    def pet_up(self, i):
        nm = PETS[i][0]
        if nm not in self.pets:
            self.say("\u672a\u6536\u670d " + nm)
            return
        lv = self.pets[nm]
        if lv >= 20:
            self.say(nm + " \u5df2\u6ee1\u7ea7")
            return
        cost = 12 + lv * 8
        if self.yuan < cost:
            self.say("\u4e39\u5143\u4e0d\u8db3\uff0c%s \u5347\u7ea7\u9700 %d" % (nm, cost))
            return
        self.yuan -= cost
        self.pets[nm] = lv + 1
        self.pet_up_n = getattr(self, 'pet_up_n', 0) + 1
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        self.say("%s \u5347\u81f3 %d \u7ea7" % (nm, lv + 1))
        self.save_game()
        self.draw_pet()

    def draw_bound(self, offx, offy):
        mb = getattr(self, 'mb', None)
        if not mb:
            return
        c = self.cv
        x0, y0 = offx, offy
        x1, y1 = WORLD_W + offx, WORLD_H + offy

        def rect(xa, ya, xb, yb):
            xa = max(0, min(W, xa))
            xb = max(0, min(W, xb))
            ya = max(HUD, min(H, ya))
            yb = max(HUD, min(H, yb))
            if xb - xa < 1 or yb - ya < 1:
                return (-2000, -2000, -2000, -2000)
            return (xa, ya, xb, yb)

        c.coords(mb['ol'], *rect(0, HUD, x0, H))
        c.coords(mb['or'], *rect(x1, HUD, W, H))
        c.coords(mb['ot'], *rect(x0, HUD, x1, y0))
        c.coords(mb['ob'], *rect(x0, y1, x1, H))
        vs = (x0, x1)
        hs = (y0, y1)
        for k, vx in (('l', vs[0]), ('r', vs[1])):
            ya, yb = max(HUD, min(H, y0)), min(H, max(HUD, y1))
            if vx < -4 or vx > W + 4 or yb - ya < 2:
                c.coords(mb[k], -2000, -2000, -2000, -2000)
            else:
                c.coords(mb[k], vx, ya, vx, yb)
        for k, hy in (('t', hs[0]), ('b', hs[1])):
            xa, xb = max(0, min(W, x0)), min(W, max(0, x1))
            if hy < HUD - 2 or hy > H + 2 or xb - xa < 2:
                c.coords(mb[k], -2000, -2000, -2000, -2000)
            else:
                c.coords(mb[k], xa, hy, xb, hy)

    def draw_btns(self):
        c = self.cv
        c.delete('btns')
        items = [("\u80cc\u5305", 'E', self.toggle_bag), ("\u88c5\u5907", 'T', self.toggle_eq),
                 ("\u4efb\u52a1", 'J', self.toggle_task), ("\u89d2\u8272", 'O', self.toggle_char),
                 ("\u4e39\u56fe", 'G', self.toggle_map), ("\u5730\u56fe", 'K', self.toggle_info),
                 ("\u8d5b\u5b63", 'N', self.toggle_season), ("\u7075\u5ba0", 'P', self.toggle_pet),
                 ("\u79d8\u5883", 'C', self.cmd_dg), ("\u901a\u5929\u5854", 'V', self.cmd_tw),
                 ("\u9274\u5b9a", 'Y', self.toggle_appraise), ("\u6392\u884c", '', self.toggle_rank),
                 ("\u6d1e\u5929", '', self.toggle_dgmap), ("\u804a\u5929", '', self.toggle_chat),
                 ("\u6d3b\u52a8", '', self.toggle_lot), ("\u8bbe\u7f6e", '', self.toggle_set)]
        bw, bh, gap = 106, 24, 2
        x1 = W - 12
        y = HUD + 104
        for i, (lb, key, cmd) in enumerate(items):
            yy = y + i * (bh + gap)
            if yy + bh > H - 40:
                break
            rid = 'bs%d' % i
            c.create_rectangle(x1 - bw, yy, x1, yy + bh, fill='#1b1712', outline='#6a5230',
                               tags=('btns', rid))
            c.create_text(x1 - bw / 2, yy + bh / 2,
                          text=(lb if not key else '%s %s' % (lb, key)), fill='#d8c68a',
                          font=(F, 10), tags=('btns', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, f=cmd: f())
        c.tag_raise('btns')

    def toggle_lot(self):
        self.show_lot = not getattr(self, 'show_lot', False)
        if not self.show_lot:
            self.lot_detail_i = -1
        self.draw_lot()

    def act_meta(self):
        if not hasattr(self, '_act_meta'):
            self._act_meta = [
        ("pill", "\u4e39\u836f\u9601", 200, "\u968f\u673a\u83b7\u5f97\u4e39\u836f\u6216\u4e39\u5143", "\u4e39\u836f\u62bd\u5956\u8ba1\u5165\u8d5b\u5b63\u62bd\u5956\u6b21\u6570"),
        ("eq", "\u5b9d\u5668\u9601", 300, "\u968f\u673a\u672a\u9274\u5b9a\u88c5\u5907\u4e00\u4ef6", "\u9274\u5b9a\u540e\u968f\u673a\u751f\u6210\u8bcd\u6761"),
        ("pet", "\u7075\u5ba0\u9601", 250, "\u6536\u670d\u7075\u5ba0\u6216\u5df2\u6709\u7075\u5ba0\u5347\u4e00\u7ea7", "\u672a\u51fa\u6218\u7075\u5ba0\u81ea\u52a8\u51fa\u6218"),
        ("exp", "\u5386\u7ec3\u4efb\u52a1", 120, "\u83b7\u5f97\u4fee\u4e3a\uff0c\u52a9\u529b\u5883\u754c\u7a81\u7834", "\u4fee\u4e3a\u5956\u52b1\u968f\u5883\u754c\u63d0\u5347"),
        ("yuan", "\u8d22\u6e90\u798f\u5730", 100, "\u83b7\u5f97\u4e00\u7b14\u968f\u673a\u4e39\u5143", "\u5956\u52b1\u6709\u5c0f\u5e45\u5ea6\u968f\u673a\u6ce2\u52a8"),
        ("dun", "\u964d\u5996\u526f\u672c", 260, "\u83b7\u5f97\u4e39\u836f\u4e0e\u672a\u9274\u5b9a\u88c5\u5907", "\u526f\u672c\u5956\u52b1\u76f4\u63a5\u5165\u5305"),
        ("body", "\u6dec\u4f53\u79d8\u5883", 220, "\u6c38\u4e45\u63d0\u5347\u653b\u51fb\u3001\u9632\u5fa1\u3001\u6c14\u8840\u57fa\u7840\u503c", "\u57fa\u7840\u5c5e\u6027\u968f\u5883\u754c\u6210\u957f"),
        ("drop", "\u5bfb\u5b9d\u79d8\u5883", 240, "\u6389\u843d\u500d\u7387\u52a0\u4e00\u5e76\u83b7\u5f97\u4e39\u836f", "\u63d0\u5347\u540e\u7eed\u6389\u843d\u6536\u76ca"),
        ("grow", "\u9020\u5316\u6d1e\u5929", 280, "\u6c38\u4e45\u6210\u957f\u7387 +0.10%", "\u6210\u957f\u7387\u5f71\u54cd\u57fa\u7840\u5c5e\u6027"),
        ("pet2", "\u7075\u517d\u8bd5\u70bc", 230, "\u5df2\u6709\u7075\u5ba0\u5347\u7ea7\uff0c\u65e0\u7075\u5ba0\u5219\u968f\u673a\u6536\u670d", "\u7075\u5ba0\u7b49\u7ea7\u4e0a\u9650\u4e8c\u5341"),
        ("eq2", "\u6cd5\u5b9d\u79d8\u5883", 320, "\u9ad8\u6982\u7387\u672a\u9274\u5b9a\u88c5\u5907\u4e00\u4ef6", "\u54c1\u8d28\u6743\u91cd\u9ad8\u4e8e\u5b9d\u5668\u9601"),
        ("pill2", "\u4e39\u65b9\u8bd5\u70bc", 180, "\u968f\u673a\u4e39\u836f\u4e24\u679a\uff0c\u6982\u7387\u989d\u5916\u4e00\u679a", "\u4e39\u836f\u76f4\u63a5\u8fdb\u5165\u80cc\u5305"),
        ("lot", "\u5929\u673a\u5366\u8c61", 150, "\u968f\u673a\u4fee\u4e3a\u3001\u4e39\u5143\u3001\u4e39\u836f\u3001\u88c5\u5907\u6216\u7075\u5ba0", "\u5366\u8c61\u7ed3\u679c\u7531\u7cfb\u7edf\u968f\u673a"),
                ]
        return self._act_meta

    def lot_detail_open(self, i):
        if 0 <= i < len(self.act_meta()):
            self.lot_detail_i = i
            self.draw_lot()

    def lot_detail_close(self):
        self.lot_detail_i = -1
        self.draw_lot()

    def draw_lot(self):
        c = self.cv
        c.delete('lotp')
        if not getattr(self, 'show_lot', False):
            return
        meta = self.act_meta()
        di = getattr(self, 'lot_detail_i', -1)
        if not (0 <= di < len(meta)):
            di = -1
            self.lot_detail_i = -1
        x0, y0, w0, h0 = 250, 112, 700, 470
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('lotp',))
        c.create_text(x0, y0 - 18, text="\u6d3b \u52a8 \u5e7f \u573a", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('lotp',))
        c.create_text(x0 + w0, y0 - 18, text="ESC \u5173\u95ed\u3000\u70b9\u51fb\u6d3b\u52a8\u5361\u7247\u5c55\u5f00\u8be6\u60c5", fill=DIM, anchor='e',
                      font=(F, 10), tags=('lotp',))
        for i, (kind, label, cost, desc, rule) in enumerate(meta):
            col = i // 7
            row = i % 7
            xx = x0 + col * 345
            yy = y0 + 40 + row * 36
            rid = 'lotrow%d' % i
            c.create_rectangle(xx, yy, xx + 330, yy + 30, fill='#15110c', outline='#3a2f1c',
                               tags=('lotp', rid))
            c.create_text(xx + 10, yy + 15, text=label, fill='#f0d890', anchor='w',
                          font=(F, 10, 'bold'), tags=('lotp', rid))
            c.create_text(xx + 320, yy + 15, text='%d \u4e39\u5143' % cost, fill='#d8c68a', anchor='e',
                          font=(F, 10), tags=('lotp', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, _i=i: self.lot_detail_open(_i))
        if di >= 0:
            kind, label, cost, desc, rule = meta[di]
            bx0, by0, bx1, by1 = 320, 180, 680, 420
            c.create_rectangle(bx0, by0, bx1, by1, fill='#171310', outline='#c8a452', width=2,
                               tags=('lotp', 'lotdetail'))
            c.create_text(bx0 + 18, by0 + 24, text=label, fill='#f0d890', anchor='w',
                          font=(F, 13, 'bold'), tags=('lotp', 'lotdetail'))
            c.create_text(bx0 + 18, by0 + 58, text=desc, fill='#c8beaa', anchor='w',
                          font=(F, 10), tags=('lotp', 'lotdetail'))
            c.create_text(bx0 + 18, by0 + 88, text=rule, fill='#9a9284', anchor='w',
                          font=(F, 9), tags=('lotp', 'lotdetail'))
            last = '\u3001'.join(getattr(self, 'act_last', {}).get(kind, [])[-3:]) or '\u6682\u65e0\u8bb0\u5f55'
            c.create_text(bx0 + 18, by0 + 126, text=last, fill='#7be0d8', anchor='w',
                          font=(F, 9), tags=('lotp', 'lotdetail'))
            c.create_text(bx1 - 28, by0 + 18, text="\u5173\u95ed", fill='#e8d08a',
                          anchor='center', font=(F, 10, 'bold'), tags=('lotp', 'lotdetail', 'lotdetail_close'))
            c.tag_bind('lotdetail_close', '<Button-1>', lambda e: self.lot_detail_close())
            c.create_rectangle(bx0 + 120, by1 - 52, bx1 - 120, by1 - 18, fill='#2e2412',
                               outline='#a8863c', tags=('lotp', 'lotdetail', 'lotdetail_go'))
            c.create_text((bx0 + bx1) // 2, by1 - 35, text="\u53c2\u4e0e\uff08%d \u4e39\u5143\uff09" % cost,
                          fill='#f0d890', font=(F, 11, 'bold'), tags=('lotp', 'lotdetail', 'lotdetail_go'))
            c.tag_bind('lotdetail_go', '<Button-1>', lambda e, _k=kind: self.act_draw(_k))
        c.tag_raise('lotp')

    def act_draw(self, kind):
        meta = [x for x in self.act_meta() if x[0] == kind]
        if not meta:
            return
        cost = meta[0][2]
        if self.yuan < cost:
            self.say("\u4e39\u5143\u4e0d\u8db3\u3000%s\u9700 %d" % (meta[0][1], cost))
            return
        res = ''
        if kind == 'pill':
            r = random.random() * (LOT_N + 1)
            acc = 0
            pick = None
            for nm, cnt, wt in LOTTERY:
                acc += wt
                if r < acc:
                    pick = (nm, cnt)
                    break
            if pick:
                self.inv[pick[0]] = self.inv.get(pick[0], 0) + pick[1]
                res = "%s\u00d7%d" % pick
            else:
                self.yuan += 500
                res = "\u4e39\u5143\u00d7500"
            self.sea_lot = getattr(self, 'sea_lot', 0) + 1
        elif kind == 'eq':
            q = random.choices([0, 1, 2, 3, 4, 5, 6], weights=[35, 28, 18, 10, 5, 3, 1])[0]
            it = self.make_eq(q, self.mtier(), random.randrange(6), False)
            self.to_bag(it)
            res = "%s\u00b7%s" % (QUAL[q][0], EQUIP_N[it['slot']])
        elif kind == 'pet':
            p = random.choice(PETS)[0]
            if p not in self.pets:
                self.pets[p] = 1
                if not self.pet:
                    self.pet = p
            else:
                self.pets[p] = min(20, self.pets.get(p, 0) + 1)
            res = "%s Lv%d" % (p, self.pets[p])
        elif kind == 'exp':
            g = max(1, int(exp_req(self.tier) * 0.35) + self.mtier())
            self.exp += g
            res = "\u4fee\u4e3a +%s" % fmtn(g)
        elif kind == 'yuan':
            g = random.randint(80, 320)
            self.yuan += g
            res = "\u4e39\u5143 +%s" % fmtn(g)
        elif kind == 'dun':
            pn = random.choice(list(PILLS.keys()))
            self.inv[pn] = self.inv.get(pn, 0) + 1
            q = random.choices([1, 2, 3], weights=[45, 35, 20])[0]
            it = self.make_eq(q, self.mtier(), random.randrange(6), False)
            self.to_bag(it)
            res = pn + "\u00b7\u672a\u9274\u5b9a\u88c5\u5907"
        elif kind == 'body':
            self.fatk += 2 + self.mtier() // 4
            self.fdf += 2
            self.fhp += 10 + self.mtier() // 2
            res = "\u653b\u9632\u6cbb\u6c38\u4e45\u63d0\u5347"
        elif kind == 'drop':
            self.mul_n += 1
            pn = random.choice(list(PILLS.keys()))
            self.inv[pn] = self.inv.get(pn, 0) + 1
            res = "\u6389\u843d\u500d\u7387 +1"
        elif kind == 'grow':
            self.grow += 0.001
            res = "\u6210\u957f +0.10%"
        elif kind == 'pet2':
            if self.pets:
                p = random.choice(list(self.pets.keys()))
                self.pets[p] = min(20, self.pets.get(p, 0) + 1)
            else:
                p = random.choice(PETS)[0]
                self.pets[p] = 1
                if not self.pet:
                    self.pet = p
            res = "%s Lv%d" % (p, self.pets[p])
        elif kind == 'eq2':
            q = random.choices([2, 3, 4, 5, 6], weights=[30, 28, 22, 12, 8])[0]
            it = self.make_eq(q, self.mtier(), random.randrange(6), False)
            self.to_bag(it)
            res = "%s\u00b7%s" % (QUAL[q][0], EQUIP_N[it['slot']])
        elif kind == 'pill2':
            pn = random.choice(list(PILLS.keys()))
            n = 2 + (1 if random.random() < 0.25 else 0)
            self.inv[pn] = self.inv.get(pn, 0) + n
            res = "%s\u00d7%d" % (pn, n)
        else:
            lr = random.random()
            if lr < 0.22:
                g = max(1, int(exp_req(self.tier) * 0.35) + self.mtier())
                self.exp += g
                res = "\u4fee\u4e3a +%s" % fmtn(g)
            elif lr < 0.44:
                g = random.randint(80, 320)
                self.yuan += g
                res = "\u4e39\u5143 +%s" % fmtn(g)
            elif lr < 0.66:
                pn = random.choice(list(PILLS.keys()))
                self.inv[pn] = self.inv.get(pn, 0) + 1
                res = pn
            elif lr < 0.84:
                q = random.choices([0, 1, 2, 3, 4, 5, 6], weights=[35, 28, 18, 10, 5, 3, 1])[0]
                it = self.make_eq(q, self.mtier(), random.randrange(6), False)
                self.to_bag(it)
                res = "%s\u00b7%s" % (QUAL[q][0], EQUIP_N[it['slot']])
            else:
                p = random.choice(PETS)[0]
                self.pets[p] = min(20, self.pets.get(p, 0) + 1)
                if not self.pet:
                    self.pet = p
                res = "%s Lv%d" % (p, self.pets[p])
        self.yuan -= cost
        self.lot_n = getattr(self, 'lot_n', 0) + 1
        self.act_last = getattr(self, 'act_last', {})
        for m in self.act_meta():
            self.act_last.setdefault(m[0], [])
        self.act_last[kind] = (self.act_last[kind] + [res])[-6:]
        self.ach_check()
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        self.save_game()
        self.say("%s\uff1a%s" % (meta[0][1], res))
        self.sfx('lot')
        self.draw_lot()
        if self.bag_open:
            self.draw_bag()

    def kof(self, a):
        return self.bind.get(a) or DEFAULT_BIND[a]

    def set_bind(self, a, k):
        k = k.lower()
        for oa in list(self.bind):
            if self.bind.get(oa) == k:
                self.bind[oa] = DEFAULT_BIND[oa]
        self.bind[a] = k

    def toggle_keys(self):
        self.show_keys = not getattr(self, 'show_keys', False)
        if self.show_keys:
            self.show_set = False
            self.keys_off = 0
        self.draw_keys()

    def keys_scroll(self, dv):
        if not getattr(self, 'show_keys', False):
            return
        total = len(BIND_LABEL)
        vis = 12
        self.keys_off = max(0, min(getattr(self, 'keys_off', 0) + dv, max(0, total - vis)))
        self.draw_keys()

    def draw_keys(self):
        c = self.cv
        c.delete('keyp')
        if not getattr(self, 'show_keys', False):
            return
        acts = list(BIND_LABEL.keys())
        vis = 12
        off = max(0, min(getattr(self, 'keys_off', 0), max(0, len(acts) - vis)))
        self.keys_off = off
        x0, y0, w0, h0 = 360, 86, 480, 58 + vis * 40 + 44
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('keyp',))
        c.create_text(x0, y0 - 18, text="\u5feb\u6377\u952e", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('keyp',))
        c.create_text(x0 + w0, y0 - 18, text="ESC \u5173\u95ed\u3000\u6ed1\u52a8\u9009\u9879\u3000\u70b9\u884c\u6309\u952e",
                      fill=DIM, anchor='e', font=(F, 10), tags=('keyp',))
        for k, a in enumerate(acts[off:off + vis]):
            yy = y0 + 12 + k * 40
            rid = 'keyr%d' % (off + k)
            c.create_rectangle(x0 + 6, yy, x0 + w0 - 6, yy + 32, fill='#17140f',
                               outline='#3a2e1a', tags=('keyp', rid))
            c.create_text(x0 + 20, yy + 16, text=BIND_LABEL[a], fill=INK, anchor='w',
                          font=(F, 11), tags=('keyp', rid))
            cap = "\u6309\u65b0\u952e\u2026" if self.key_act == a else self.kof(a).upper()
            c.create_text(x0 + w0 - 24, yy + 16, text=cap, fill='#e8d08a', anchor='e',
                          font=(F, 11, 'bold'), tags=('keyp', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, aa=a: self.pick_bind(aa))
        yy = y0 + h0 - 38
        c.create_rectangle(x0 + 6, yy, x0 + w0 - 6, yy + 32, fill='#2a2016',
                           outline='#6a5230', tags=('keyp', 'keyreset'))
        c.create_text(x0 + w0 / 2, yy + 16, text="\u6062\u590d\u9ed8\u8ba4\u6309\u952e",
                      fill='#e8d08a', anchor='center', font=(F, 10, 'bold'), tags=('keyp', 'keyreset'))
        c.tag_bind('keyreset', '<Button-1>', lambda e: self.reset_bind())
        c.tag_raise('keyp')

    def pick_bind(self, a):
        self.key_act = a
        self.draw_keys()

    def reset_bind(self):
        self.bind = dict(DEFAULT_BIND)
        self.key_act = None
        self.save_game()
        self.draw_keys()

    def toggle_set(self):
        self.show_set = not self.show_set
        self.draw_set()

    def draw_set(self):
        c = self.cv
        c.delete('setp')
        if not self.show_set:
            return
        x0, y0, w0, h0 = 380, 100, 440, 444
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('setp',))
        c.create_text(x0, y0 - 18, text="\u8bbe\u3000\u7f6e", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('setp',))
        c.create_text(x0 + w0, y0 - 18, text="ESC \u5173\u95ed", fill=DIM, anchor='e',
                      font=(F, 10), tags=('setp',))
        rows = [("\u80cc\u666f\u97f3\u4e50\uff08\u968f\u56fe\u6362\u66f2\uff09", 'music_on', self.toggle_music),
                ("\u97f3\u6548", 'sfx_on', None),
                ("\u81ea\u52a8\u670d\u4e39", 'auto_eat', None),
                ("\u6247\u5f62\u89c6\u91ce", 'cone_on', None),
                ("\u79bb\u7ebf\u966a\u4fee", 'guest_on', None)]
        for i, (nm, key, cmd) in enumerate(rows):
            yy = y0 + 12 + i * 52
            on = bool(getattr(self, key, False))
            rid = 'setr%d' % i
            c.create_rectangle(x0 + 6, yy, x0 + w0 - 6, yy + 40, fill='#17140f',
                               outline='#3a2e1a', tags=('setp', rid))
            c.create_text(x0 + 20, yy + 20, text=nm, fill=INK, anchor='w',
                          font=(F, 11), tags=('setp', rid))
            c.create_rectangle(x0 + w0 - 96, yy + 8, x0 + w0 - 16, yy + 32,
                               fill=('#2e4a36' if on else '#2a2016'), outline='#6a5230',
                               tags=('setp', rid))
            c.create_text(x0 + w0 - 56, yy + 20, text=("\u5f00" if on else "\u5173"),
                          fill=('#8ad0a0' if on else '#8a8070'), font=(F, 10, 'bold'),
                          tags=('setp', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, f=cmd, k=key: self.set_flip(k, f))
        yy = y0 + 12 + len(rows) * 52
        c.create_rectangle(x0 + 6, yy, x0 + w0 - 6, yy + 40, fill='#17140f',
                           outline='#3a2e1a', tags=('setp', 'setname'))
        c.create_text(x0 + 20, yy + 20, text="\u9053\u53f7\uff1a%s" % self.pname, fill=INK, anchor='w',
                      font=(F, 11), tags=('setp', 'setname'))
        c.create_rectangle(x0 + w0 - 96, yy + 8, x0 + w0 - 16, yy + 32, fill='#2a2016',
                           outline='#6a5230', tags=('setp', 'setname'))
        c.create_text(x0 + w0 - 56, yy + 20, text="\u6539\u540d", fill='#e8d08a',
                      font=(F, 10, 'bold'), tags=('setp', 'setname'))
        c.tag_bind('setname', '<Button-1>', lambda e: self.ask_name())
        yy = y0 + 12 + (len(rows) + 1) * 52
        c.create_rectangle(x0 + 6, yy, x0 + w0 - 6, yy + 40, fill='#17140f',
                           outline='#3a2e1a', tags=('setp', 'setcode'))
        c.create_text(x0 + 20, yy + 20, text="\u5b58\u6863\u7801 %s" % self.sv_key.upper(), fill=INK,
                      anchor='w', font=(F, 10), tags=('setp', 'setcode'))
        c.create_rectangle(x0 + w0 - 96, yy + 8, x0 + w0 - 16, yy + 32, fill='#2a2016',
                           outline='#6a5230', tags=('setp', 'setcode'))
        c.create_text(x0 + w0 - 56, yy + 20, text="\u7ee7\u627f", fill='#e8d08a',
                      font=(F, 10, 'bold'), tags=('setp', 'setcode'))
        c.tag_bind('setcode', '<Button-1>', lambda e: self.ask_code())
        yy = y0 + 12 + (len(rows) + 2) * 52
        c.create_rectangle(x0 + 6, yy, x0 + w0 - 6, yy + 40, fill='#17140f',
                           outline='#3a2e1a', tags=('setp', 'setinv'))
        c.create_text(x0 + 20, yy + 20, text="\u9080\u8bf7\u7801 %s" % self.code_invite(), fill='#9fb8a2',
                      anchor='w', font=(F, 10), tags=('setp', 'setinv'))
        c.create_rectangle(x0 + w0 - 176, yy + 8, x0 + w0 - 96, yy + 32, fill='#2a2016',
                           outline='#6a5230', tags=('setp', 'inv1'))
        c.create_text(x0 + w0 - 136, yy + 20, text="\u586b\u9080\u8bf7", fill='#e8d08a',
                      font=(F, 9, 'bold'), tags=('setp', 'inv1'))
        c.create_rectangle(x0 + w0 - 92, yy + 8, x0 + w0 - 16, yy + 32, fill='#2e4a36',
                           outline='#6a5230', tags=('setp', 'inv2'))
        c.create_text(x0 + w0 - 54, yy + 20, text="\u9886\u5956", fill='#8ad0a0',
                      font=(F, 9, 'bold'), tags=('setp', 'inv2'))
        c.tag_bind('inv1', '<Button-1>', lambda e: self.ask_invite())
        c.tag_bind('inv2', '<Button-1>', lambda e: self.inv_claim())
        yy = y0 + 12 + (len(rows) + 3) * 52
        sn, sname, sd = season_info()
        c.create_rectangle(x0 + 6, yy, x0 + w0 - 6, yy + 40, fill='#17140f',
                           outline='#3a2e1a', tags=('setp', 'setver'))
        c.create_text(x0 + 20, yy + 20, anchor='w', fill=INK, font=(F, 10),
                      text="\u7248\u672c %s\u3000\u7b2c%d\u5b63\u00b7%s\u3000\u4f59 %d \u5929" % (VER, sn, sname, sd),
                      tags=('setp', 'setver'))
        c.create_rectangle(x0 + w0 - 96, yy + 8, x0 + w0 - 16, yy + 32, fill='#2a2016',
                           outline='#6a5230', tags=('setp', 'setver'))
        c.create_text(x0 + w0 - 56, yy + 20, text="\u68c0\u6d4b\u66f4\u65b0", fill='#e8d08a',
                      font=(F, 9, 'bold'), tags=('setp', 'setver'))
        c.tag_bind('setver', '<Button-1>', lambda e: self.upd_btn())
        c.create_text(x0 + 6, y0 + h0 - 16, text="\u5b58\u6863\u7801\u7ba1\u6362\u7535\u8111\uff1b\u628a\u9080\u8bf7\u7801\u7ed9\u65b0\u4eba\uff0c\u4ed6\u586b\u4f60\u7801\u4f60\u4fe9\u5404\u5f97\u500d\u7387\u4e39",
                      fill='#6e6a62', anchor='w', font=(F, 9), tags=('setp',))
        c.tag_raise('setp')

    def upd_btn(self):
        self.say("\u6b63\u5728\u8fde\u63a5\u4e91\u7aef\u67e5\u8be2\u7248\u672c\u2026")
        self.check_update()
        self.draw_set()

    def set_flip(self, key, cmd=None):
        if cmd:
            cmd()
        else:
            setattr(self, key, not getattr(self, key, False))
        if key == 'cone_on':
            self.cone_st = None
        self.draw_set()

    def ask_name(self):
        self.show_name = True
        self.name_buf = self.pname if self.pname != "\u65e0\u540d\u6563\u4fee" else ''
        self.draw_name()

    def draw_name(self):
        c = self.cv
        c.delete('namep')
        x0, y0, w0, h0 = 380, 210, 440, 206
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('namep',))
        c.create_text(x0, y0 - 18, text="\u9053\u3000\u53f7", fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('namep',))
        c.create_text(x0 + w0, y0 - 18, text="ESC \u53d6\u6d88", fill=DIM, anchor='e',
                      font=(F, 10), tags=('namep',))
        c.create_rectangle(x0 + 40, y0 + 12, x0 + w0 - 40, y0 + 60, fill='#17140f',
                           outline='#6a5230', tags=('namep',))
        c.create_text(x0 + w0 / 2, y0 + 36, text=(self.name_buf or "\u8f93\u5165\u540d\u5b57") + "\uff5c",
                      fill=INK, font=(F, 16, 'bold'), tags=('namep',))
        c.create_text(x0 + 6, y0 + 76, text="\u76f4\u63a5\u6572\u5b57\u6bcd\u6216\u6570\u5b57\uff0c\u9000\u683c\u5220\u9664\uff0c\u6700\u591a 8 \u4f4d",
                      fill=DIM, anchor='w', font=(F, 9), tags=('namep',))
        presets = ["\u9752\u4e91\u5251\u5ba2", "\u4e39\u971e\u5b50", "\u767d\u8863\u6e21\u5ba2", "\u8d64\u9704\u771f\u4eba"]
        for i, pn in enumerate(presets):
            rid = 'npres%d' % i
            cw = (w0 - 24) // 2
            xx = x0 + 6 + (i % 2) * cw
            yy = y0 + 94 + (i // 2) * 34
            c.create_rectangle(xx, yy, xx + cw - 6, yy + 26, fill='#1a1710',
                               outline='#3a2e1a', tags=('namep', rid))
            c.create_text(xx + (cw - 6) / 2, yy + 13, text=pn, fill=INK, font=(F, 10),
                          tags=('namep', rid))
            c.tag_bind(rid, '<Button-1>', lambda e, v=pn: self.name_pick(v))
        c.create_rectangle(x0 + w0 - 150, y0 + h0 - 40, x0 + w0 - 40, y0 + h0 - 10,
                           fill='#2e4a36', outline='#6a5230', tags=('namep', 'nok'))
        c.create_text(x0 + w0 - 95, y0 + h0 - 25, text="\u786e\u5b9a", fill='#8ad0a0',
                      font=(F, 10, 'bold'), tags=('namep', 'nok'))
        c.tag_bind('nok', '<Button-1>', lambda e: self.name_done())
        c.tag_raise('namep')

    def ask_code(self):
        self.code_mode = 'inherit'
        self.show_code = True
        self.code_buf = ''
        self.draw_code()

    def ask_invite(self):
        if getattr(self, 'inv_by', ''):
            self.say("\u5df2\u7ecf\u586b\u8fc7\u9080\u8bf7\u7801 %s\u3000\u4e0d\u80fd\u518d\u586b" % self.inv_by)
            return
        self.code_mode = 'invite'
        self.show_code = True
        self.code_buf = ''
        self.draw_code()

    def draw_code(self):
        c = self.cv
        c.delete('codep')
        x0, y0, w0, h0 = 380, 210, 440, 226
        c.create_rectangle(x0 - 8, y0 - 36, x0 + w0 + 8, y0 + h0, fill='#0e0c09',
                           outline='#8a6b34', width=2, tags=('codep',))
        inv = getattr(self, 'code_mode', 'inherit') == 'invite'
        c.create_text(x0, y0 - 18, text=("\u586b \u9080 \u8bf7 \u7801" if inv else "\u7ee7 \u627f \u5b58 \u6863"),
                      fill=GOLD, anchor='w',
                      font=(F, 13, 'bold'), tags=('codep',))
        c.create_text(x0 + w0, y0 - 18, text="ESC \u53d6\u6d88", fill=DIM, anchor='e',
                      font=(F, 10), tags=('codep',))
        c.create_text(x0 + 6, y0 + 8,
                      text=("\u6211\u7684\u9080\u8bf7\u7801 %s" % self.code_invite()) if inv
                      else ("\u672c\u673a\u5b58\u6863\u7801 %s" % self.sv_key.upper()),
                      fill='#9fb8a2', anchor='w', font=(F, 10), tags=('codep',))
        c.create_rectangle(x0 + 40, y0 + 22, x0 + w0 - 40, y0 + 70, fill='#17140f',
                           outline='#6a5230', tags=('codep',))
        c.create_text(x0 + w0 / 2, y0 + 46,
                      text=(self.code_buf or ("\u8f93\u5165\u5bf9\u65b9\u7684\u9080\u8bf7\u7801" if inv else "\u8f93\u5165\u53e6\u4e00\u53f0\u7535\u8111\u7684\u5b58\u6863\u7801")) + "\uff5c",
                      fill=INK, font=(F, 15, 'bold'), tags=('codep',))
        c.create_text(x0 + 6, y0 + 86,
                      text=("\u516b\u4f4d\u6570\u5b57\u4e0e\u5b57\u6bcd a-f\uff1b\u586b\u4e00\u6b21\u5373\u7ed1\u5b9a\uff0c\u4f60\u4fe9\u5404\u5f97\u4e00\u9897\u500d\u7387\u4e39" if inv
                            else "\u6570\u5b57\u4e0e\u5b57\u6bcd a-f\uff0c\u5171 10 \u4f4d\uff1b\u8f93\u5b8c\u56de\u8f66\u5373\u63a5\u7ba1\u90a3\u4efd\u8fdb\u5ea6"),
                      fill=DIM, anchor='w', font=(F, 9), tags=('codep',))
        c.create_text(x0 + 6, y0 + 108,
                      text=("\u6bcf\u53f0\u7535\u8111\u53ea\u80fd\u7ed1\u4e00\u4e2a\u9080\u8bf7\u7801" if inv
                            else "\u5f53\u524d\u8fdb\u5ea6\u4f1a\u88ab\u8fd9\u4efd\u5b58\u6863\u66ff\u6362\uff0c\u4e0d\u53e6\u7559\u5907\u4efd"),
                      fill='#a07858', anchor='w', font=(F, 9), tags=('codep',))
        c.create_rectangle(x0 + w0 - 150, y0 + h0 - 46, x0 + w0 - 40, y0 + h0 - 16,
                           fill='#2e4a36', outline='#6a5230', tags=('codep', 'cok'))
        c.create_text(x0 + w0 - 95, y0 + h0 - 31, text="\u7ee7\u627f", fill='#8ad0a0',
                      font=(F, 10, 'bold'), tags=('codep', 'cok'))
        c.tag_bind('cok', '<Button-1>', lambda e: self.code_done())
        c.tag_raise('codep')

    def code_close(self):
        try:
            self.cv.delete('codep')
        except Exception:
            pass
        self.show_code = False

    def code_done(self):
        if getattr(self, 'code_mode', 'inherit') == 'invite':
            self.invite_done()
            return
        v = ''.join(ch for ch in (getattr(self, 'code_buf', '') or '').lower()
                    if ch in '0123456789abcdef')[:16]
        if len(v) < 6:
            self.say("\u5b58\u6863\u7801\u81f3\u5c11 6 \u4f4d")
            return
        self.say("\u6b63\u5728\u4e91\u7aef\u627e\u8fd9\u4efd\u5b58\u6863\u2026")
        d = self._load_cloud(v)
        if not isinstance(d, dict):
            self.say("\u4e91\u7aef\u6ca1\u6709\u8fd9\u4e2a\u5b58\u6863\u7801\u3000\u6838\u5bf9\u4e00\u4e0b\u518d\u8f93")
            return
        d['sk'] = v
        try:
            open(SAVE_PATH, 'w', encoding='utf-8').write(
                save_code(json.dumps(d, ensure_ascii=False).encode('utf-8')))
        except Exception:
            self.say("\u5199\u672c\u5730\u5b58\u6863\u5931\u8d25\u3000\u6362\u53f0\u673a\u5668\u518d\u8bd5")
            return
        self.sv_key = v
        self.code_close()
        self.load_save()
        self.refresh_stats()
        self.hp = min(self.hp, self.maxhp)
        self.fix_map()
        self.save_game()
        self.say("\u5df2\u63a5\u7ba1\u5b58\u6863 %s\u3000\u9053\u53f7 %s\u3000\u5883\u754c %s"
                 % (v.upper(), self.pname, REALM[min(self.tier, len(REALM) - 1)]))

    def invite_done(self):
        v = ''.join(ch for ch in (getattr(self, 'code_buf', '') or '').upper()
                    if ch in '0123456789ABCDEF')[:8]
        if len(v) != 8:
            self.say("\u9080\u8bf7\u7801\u662f\u516b\u4f4d\u3000\u518d\u6838\u5bf9\u4e00\u4e0b")
            return
        if v == self.code_invite():
            self.say("\u8fd9\u662f\u4f60\u81ea\u5df1\u7684\u9080\u8bf7\u7801\u3000\u586b\u522b\u4eba\u7684\u624d\u7b97")
            return
        if getattr(self, 'inv_by', ''):
            self.say("\u5df2\u7ecf\u586b\u8fc7\u9080\u8bf7\u7801 %s" % self.inv_by)
            return
        if getattr(self, 'inv_busy', False):
            self.say("\u7ed1\u5b9a\u4e2d\u3000\u8bf7\u7a0d\u5019")
            return
        self.inv_busy = True
        me = '%08X' % (binascii.crc32((getattr(self, 'sv_key', '') or 'anon').encode()) & 0xffffffff)
        threading.Thread(target=self._invite_bind_bg, args=(v, me), daemon=True).start()

    def _invite_bind_bg(self, v, me):
        body = json.dumps({'id': me, 'n': self.pname}).encode('utf-8')
        try:
            req = urllib.request.Request(self.inv_url(v), data=body, method='POST',
                                         headers={'User-Agent': 'curl/8.0',
                                                  'Content-Type': 'application/json'})
            urllib.request.urlopen(req, timeout=8).read()
        except Exception:
            try:
                self.root.after(0, self._invite_bind_fail)
            except Exception:
                pass
            return
        try:
            self.root.after(0, lambda: self._invite_bind_ok(v))
        except Exception:
            pass

    def _invite_bind_fail(self):
        self.inv_busy = False
        self.say("\u7f51\u7edc\u6ca1\u901a\u3000\u7a0d\u540e\u518d\u586b\u9080\u8bf7\u7801")

    def _invite_bind_ok(self, v):
        self.inv_busy = False
        self.inv_by = v
        self.inv['\u500d\u7387\u4e39'] = self.inv.get('\u500d\u7387\u4e39', 0) + 1
        self.refresh_stats()
        self.code_close()
        self.toast("\u9080 \u8bf7 \u5df2 \u7ed1 \u5b9a", "\u53cc\u65b9\u5404\u5f97\u500d\u7387\u4e39 \u00d71", "\u62db\u4f60\u7684\u4eba\u80fd\u9886\u5230\u5956\u52b1")
        self.say("\u5df2\u7ed1\u5b9a\u9080\u8bf7\u7801 %s\u3000\u83b7\u5f97\u500d\u7387\u4e39 \u00d71" % v)
        self.save_game()

    def inv_claim(self):
        self.say("\u6b63\u5728\u4e91\u7aef\u6570\u4f60\u62db\u6765\u7684\u4eba\u2026")
        threading.Thread(target=self._claim_bg, daemon=True).start()

    def _claim_bg(self):
        try:
            req = urllib.request.Request(self.inv_url() + '/json?poll=1&since=all',
                                         headers={'User-Agent': 'curl/8.0'})
            raw = urllib.request.urlopen(req, timeout=8).read().decode('utf-8', 'ignore')
        except Exception:
            self.root.after(0, lambda: self.say("\u4e91\u7aef\u4e0d\u901a\u3000\u7a0d\u540e\u518d\u9886"))
            return
        ids = set()
        for ln in raw.splitlines():
            try:
                m = json.loads(ln)
            except Exception:
                continue
            if m.get('event') == 'message' and m.get('message'):
                try:
                    ids.add(str(json.loads(m['message']).get('id') or '')[:16])
                except Exception:
                    pass
        n = len([i for i in ids if i])
        self.root.after(0, lambda: self._claim_done(n))

    def _claim_done(self, n):
        got = max(0, int(getattr(self, 'inv_got', 0)))
        add = min(30, max(0, n - got))
        self.inv_got = max(got, n)
        if add <= 0:
            self.say("\u6682\u65e0\u53ef\u9886\u7684\u9080\u8bf7\u5956\u52b1\u3000\u5df2\u9886 %d \u4eba" % got)
            return
        self.inv['\u500d\u7387\u4e39'] = self.inv.get('\u500d\u7387\u4e39', 0) + add
        self.refresh_stats()
        self.toast("\u9080 \u8bf7 \u5956 \u52b1", "\u500d\u7387\u4e39 \u00d7%d" % add, "\u7d2f\u8ba1\u62db\u6765 %d \u4eba" % n)
        self.say("\u9886\u5230\u9080\u8bf7\u5956\u52b1\uff1a\u500d\u7387\u4e39 \u00d7%d\u3000\u7d2f\u8ba1 %d \u4eba" % (add, n))
        self.save_game()
        self.draw_set()

    def name_pick(self, v):
        self.name_buf = v
        self.draw_name()

    def name_done(self):
        v = (self.name_buf or '').strip()[:8]
        if v:
            self.pname = v
        self.name_close()
        self.save_game()
        self.say("\u9053\u53f7\u5df2\u5b9a\u3000" + self.pname)

    def name_close(self):
        try:
            self.cv.delete('namep')
        except Exception:
            pass
        self.show_name = False

    def quit(self):
        self.save_game(sync=True)
        self.root.destroy()


if __name__ == '__main__':
    os.makedirs(BASE, exist_ok=True)
    if '--help' in sys.argv:
        print('DanJie ' + VER)
        print('WASD/arrows move, F pickup, E bag, K map, J task, P pet, O char, H idle, Space pause.')
        print('Args: --shot --bag --bagdetail --lot --eq --map --mapi --idle --task --char --appr --synth --stat --menu --log --upd --pillf --dg')
        sys.exit(0)
    SHOT_ARGS = ('--shot', '--map', '--eq', '--bag', '--idle', '--pause', '--help', '--pillf',
                 '--net', '--mapi', '--task', '--char', '--pnum', '--bld',
                 '--appr', '--synth', '--newmap', '--folio', '--stat', '--keys', '--dg', '--bagdetail', '--lot')
    Game(shot=any(a in sys.argv for a in SHOT_ARGS)).root.mainloop()










