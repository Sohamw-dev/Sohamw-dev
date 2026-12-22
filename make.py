from math import sin, cos, pi

info = ["Sohamw-dev ----------", "OS: macOS",
        "IDE: VS Code", "Languages: JavaScript",
        "Hobbies: Coding", "Email: sohamwagh88@gmail.com"]

def text(x, y, color, s):
    return f'<text x="{x}" y="{y}" fill="{color}" xml:space="preserve">{s}</text>'

def donut(A, B):
    screen = [[" "] * 40 for _ in range(22)]
    depth = [[0] * 40 for _ in range(22)]
    for a in range(0, 628, 7):
        for b in range(0, 628, 2):
            j, i = a / 100, b / 100
            c, l, f, d = sin(i), cos(i), sin(j), cos(j)
            e, g, n, m = sin(A), cos(A), sin(B), cos(B)
            h = d + 2
            D = 1 / (c*h*e + f*g + 5)
            t = c*h*g - f*e
            x = int(20 + 30*D*(l*h*m - t*n))
            y = int(11 + 15*D*(l*h*n + t*m))
            light = int(8*((f*e - c*d*g)*m - c*d*e - f*g - l*d*n))
            if 0 <= x < 40 and 0 <= y < 22 and D > depth[y][x]:
                depth[y][x] = D
                screen[y][x] = ".,-~:;=!*#$@"[max(light, 0)]
    return ["".join(row) for row in screen]

frames = ""
for k in range(30):
    turn = 2 * pi * k / 30
    rows = donut(turn, turn)
    body = "".join(text(20, 30 + y*16, "#58a6ff", r) for y, r in enumerate(rows))
    frames += f'<g class="f" style="animation-delay:{k/10}s">{body}</g>'

right = "".join(text(400, 100 + y*24, "#ffa657", s) for y, s in enumerate(info))
style = ("<style>.f{visibility:hidden;animation:s 3s step-end infinite}"
         "@keyframes s{0%{visibility:visible}3.333%{visibility:hidden}}</style>")

open("profile.svg", "w").write(
    '<svg xmlns="http://www.w3.org/2000/svg" width="750" height="390" '
    'font-family="monospace" font-size="14">' + style +
    '<rect width="100%" height="100%" rx="10" fill="#0d1117"/>' +
    frames + right + '</svg>')
