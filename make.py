
from math import sin, cos, pi

code = [
    'const engineer = {',
    '  name: "Soham Wagh",',
    '  role: "Aspiring DevOps Engineer",',
    '  os: "macOS, Linux, Ubuntu",',
    '  scripting: "Bash, Python",',
    '  tools: "Git, GitHub, Docker",',
    '  ci_cd: "GitHub Actions, Jenkins",',
    '  cloud: "AWS, Cloud Computing",',
    '  learning: "Kubernetes, Terraform",',
    '};',
    'while (alive) { learn(); automate(); deploy(); }'
]

def cube(A, B):
    screen = [[" "] * 40 for _ in range(22)]
    depth = [[0] * 40 for _ in range(22)]
    steps = [s / 25 for s in range(-25, 26)]

    for u in steps:
        for v in steps:
            faces = [
                (u, v, -1), (u, v, 1),
                (-1, u, v), (1, u, v),
                (u, -1, v), (u, 1, v)
            ]

            for (x, y, z), ch in zip(faces, "@$#*=+"):
                y, z = y*cos(A) - z*sin(A), y*sin(A) + z*cos(A)
                x, z = x*cos(B) + z*sin(B), z*cos(B) - x*sin(B)

                D = 1 / (z + 5)
                px = int(20 + 58*D*x)
                py = int(11 + 32*D*y)

                if 0 <= px < 40 and 0 <= py < 22 and D > depth[py][px]:
                    depth[py][px] = D
                    screen[py][px] = ch

    return ["".join(row) for row in screen]


def text(x, y, color, s):
    return (
        f'<text x="{x}" y="{y}" fill="{color}" '
        f'xml:space="preserve">{s}</text>'
    )


svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" '
    'width="750" height="390" font-family="monospace" font-size="14">'
    '<style>.f{visibility:hidden;animation:s 4s step-end infinite}'
    '@keyframes s{0%{visibility:visible}2.5%{visibility:hidden}}</style>'
    '<rect width="100%" height="100%" rx="10" fill="#0d1117"/>'
)

# Rotating 3D cube
for k in range(40):
    turn = 2 * pi * k / 40

    body = "".join(
        text(20, 30 + i*16, "#d2a8ff", r)
        for i, r in enumerate(cube(turn, turn))
    )

    svg += (
        f'<g class="f" style="animation-delay:{k/10}s">'
        f'{body}</g>'
    )

# DevOps profile typing animation
T = len(code) + 4

for i, line in enumerate(code):
    y = 100 + i * 26

    svg += (
        f'<clipPath id="c{i}">'
        f'<rect x="380" y="{y-16}" height="24" width="0">'
        f'<animate attributeName="width" values="0;0;360;360" '
        f'keyTimes="0;{i/T:.3f};{(i+1)/T:.3f};1" '
        f'dur="{T}s" repeatCount="indefinite"/>'
        f'</rect></clipPath>'
        f'<g clip-path="url(#c{i})">'
        f'{text(380, y, "#7ee787", line)}'
        f'</g>'
    )

svg += "</svg>"

with open("profile.svg", "w") as file:
    file.write(svg)

print("DevOps profile SVG generated successfully!")
