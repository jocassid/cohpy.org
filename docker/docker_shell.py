
from cmd import Cmd


class DockerShell(Cmd):

    prompt = '(docker) '

    def __init__(self, completekey='tab', stdin=None, stdout=None):
        super().__init__(completekey, stdin, stdout)

    def do_quit(self, args: str):
        return True


def main():
    DockerShell().cmdloop()


if __name__ == "__main__":
    main()


