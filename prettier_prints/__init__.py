# Chalk-style entry points: `from prettier_prints import red` -> print(red("x").bold())
# Each function returns an Output, so results chain and nest like the v2 API.
# Defined explicitly (not generated) so IDEs and type checkers can see them.
from prettier_prints.prettier_printsv2 import Output

__all__ = [
    'Output',
    'black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white',
    'bright_black', 'bright_red', 'bright_green', 'bright_yellow',
    'bright_blue', 'bright_magenta', 'bright_cyan', 'bright_white',
    'bold', 'underline', 'highlight',
]


# str() so any value (42, None, objects) can be styled; Output expects a str
def black(text) -> Output: return Output(str(text)).black()
def red(text) -> Output: return Output(str(text)).red()
def green(text) -> Output: return Output(str(text)).green()
def yellow(text) -> Output: return Output(str(text)).yellow()
def blue(text) -> Output: return Output(str(text)).blue()
def magenta(text) -> Output: return Output(str(text)).magenta()
def cyan(text) -> Output: return Output(str(text)).cyan()
def white(text) -> Output: return Output(str(text)).white()


def bright_black(text) -> Output: return Output(str(text)).bright_black()
def bright_red(text) -> Output: return Output(str(text)).bright_red()
def bright_green(text) -> Output: return Output(str(text)).bright_green()
def bright_yellow(text) -> Output: return Output(str(text)).bright_yellow()
def bright_blue(text) -> Output: return Output(str(text)).bright_blue()
def bright_magenta(text) -> Output: return Output(str(text)).bright_magenta()
def bright_cyan(text) -> Output: return Output(str(text)).bright_cyan()
def bright_white(text) -> Output: return Output(str(text)).bright_white()


def bold(text) -> Output: return Output(str(text)).bold()
def underline(text) -> Output: return Output(str(text)).underline()
def highlight(text) -> Output: return Output(str(text)).highlight()
