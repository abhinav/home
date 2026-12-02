"""Editable silent Cairo scene. Time is measured in seconds."""

import argparse
import math
import subprocess

import cairocffi as cairo


WIDTH, HEIGHT = 640, 360
FPS = 24
START_STROKE, FINISH_STROKE, FINISH_LIFT, END = 0.5, 2.5, 3.1, 4.0


def frame(seconds):
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
    ctx = cairo.Context(surface)
    ctx.set_source_rgb(0.97, 0.95, 0.89)
    ctx.paint()

    stroke = progress(seconds, START_STROKE, FINISH_STROKE)
    lift = progress(seconds, FINISH_STROKE, FINISH_LIFT)
    left, right = 92, 530
    roller_x = left + (right - left) * stroke

    ctx.set_source_rgb(0.18, 0.46, 0.43)
    ctx.rectangle(left, 134, roller_x - left, 64)
    ctx.fill()

    ctx.save()
    ctx.translate(roller_x, 166 - 72 * lift)
    ctx.rotate(-math.pi / 12 * lift)
    draw_roller(ctx)
    ctx.restore()
    return surface


def progress(seconds, start, end):
    fraction = min(1.0, max(0.0, (seconds - start) / (end - start)))
    return fraction * fraction * (3 - 2 * fraction)


def draw_roller(ctx):
    ctx.set_line_width(4)
    ctx.set_source_rgb(0.14, 0.17, 0.17)
    ctx.move_to(0, 31)
    ctx.line_to(0, 44)
    ctx.line_to(22, 44)
    ctx.line_to(22, 65)
    ctx.stroke()
    ctx.set_line_width(11)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(22, 61)
    ctx.line_to(22, 85)
    ctx.stroke()

    ctx.rectangle(-11, -32, 22, 64)
    ctx.set_source_rgb(0.35, 0.68, 0.61)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.14, 0.17, 0.17)
    ctx.set_line_width(3)
    ctx.stroke()


def render_movie(output):
    command = [
        "ffmpeg", "-v", "error", "-y",
        "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "png", "-i", "pipe:0",
        "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        output,
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        with encoder.stdin as stream:
            for index in range(math.ceil(END * FPS)):
                frame(index / FPS).write_to_png(stream)
    if encoder.returncode:
        raise subprocess.CalledProcessError(encoder.returncode, command)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", help="MP4 path, or PNG path with --at")
    parser.add_argument("--at", type=float, help="draw one frame at this time in seconds")
    args = parser.parse_args()
    if args.at is None:
        render_movie(args.output)
    else:
        frame(args.at).write_to_png(args.output)
