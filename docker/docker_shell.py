
from cmd import Cmd


class DockerShell(Cmd):

    prompt = '(docker) '

    def __init__(
            self,
            completekey: str ='tab',
            stdin=None,
            stdout=None,
    ):
        super().__init__(completekey, stdin, stdout)

    def do_build(self, args: str):
        print("Building Docker image...")

    def do_run(self, args: str):
        print("Running Docker container...")

    def do_shell(self, args: str):
        print("Opening shell in Docker container...")

    def do_quit(self, args: str):
        return True


def main():
    DockerShell().cmdloop()


if __name__ == "__main__":
    main()


