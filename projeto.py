class Musica:
    def __init__(self, titulo, artista, duracao):
        self.titulo = titulo
        self.artista = artista
        self.duracao = duracao
        self.proximo = None

    def texto(self):
        minutos = self.duracao // 60
        segundos = self.duracao % 60
        return f"{self.titulo} - {self.artista} ({minutos}:{segundos:02d})"


class Playlist:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.atual = None
        self.tamanho = 0

    def esta_vazia(self):
        return self.inicio is None

    def _procurar(self, titulo):
        anterior = None
        no = self.inicio
        posicao = 1

        while no is not None:
            if no.titulo.lower() == titulo.lower():
                return anterior, no, posicao

            anterior = no
            no = no.proximo
            posicao += 1

        return None, None, 0

    def _encaixar(self, novo, posicao):
        if posicao == 1:
            novo.proximo = self.inicio
            self.inicio = novo

            if self.fim is None:
                self.fim = novo

        elif posicao == self.tamanho + 1:
            self.fim.proximo = novo
            self.fim = novo

        else:
            anterior = self.inicio

            for i in range(posicao - 2):
                anterior = anterior.proximo

            novo.proximo = anterior.proximo
            anterior.proximo = novo

        self.tamanho += 1

    def _desligar(self, anterior, no):
        if anterior is None:
            self.inicio = no.proximo
        else:
            anterior.proximo = no.proximo

        if no == self.fim:
            self.fim = anterior

        no.proximo = None
        self.tamanho -= 1

    def adicionar(self, titulo, artista, duracao):
        self._encaixar(
            Musica(titulo, artista, duracao),
            self.tamanho + 1
        )

    def inserir(self, titulo, artista, duracao, posicao):
        if posicao < 1 or posicao > self.tamanho + 1:
            return False

        self._encaixar(
            Musica(titulo, artista, duracao),
            posicao
        )

        return True

    def remover(self, titulo):
        anterior, no, posicao = self._procurar(titulo)

        if no is None:
            return False

        proxima = no.proximo

        self._desligar(anterior, no)

        if no == self.atual:
            self.atual = proxima if proxima is not None else self.inicio

        return True

    def buscar(self, titulo):
        anterior, no, posicao = self._procurar(titulo)
        return no, posicao

    def listar(self):
        if self.esta_vazia():
            print("A playlist está vazia.")
            return

        no = self.inicio
        posicao = 1
        total = 0

        while no is not None:
            marca = " <- tocando" if no == self.atual else ""

            print(f"{posicao}. {no.texto()}{marca}")

            total += no.duracao
            no = no.proximo
            posicao += 1

        print(
            f"Total: {self.tamanho} música(s), "
            f"{total // 60} min {total % 60} s"
        )

    def proxima(self):
        if self.esta_vazia():
            return None

        if self.atual is None or self.atual.proximo is None:
            self.atual = self.inicio
        else:
            self.atual = self.atual.proximo

        return self.atual

    def voltar(self):
        if self.esta_vazia():
            return None

        if self.atual is None:
            self.atual = self.inicio

        elif self.atual == self.inicio:
            self.atual = self.fim

        else:
            no = self.inicio

            while no.proximo != self.atual:
                no = no.proximo

            self.atual = no

        return self.atual

    def mover(self, titulo, nova_posicao):
        anterior, no, posicao = self._procurar(titulo)

        if no is None or nova_posicao < 1 or nova_posicao > self.tamanho:
            return False

        self._desligar(anterior, no)
        self._encaixar(no, nova_posicao)

        return True


def ler_numero(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro.")


def ler_texto(mensagem):
    texto = input(mensagem).strip()

    while texto == "":
        texto = input("Não pode ficar vazio. " + mensagem).strip()

    return texto


def ler_dados():
    titulo = ler_texto("Título: ")
    artista = ler_texto("Artista: ")
    duracao = ler_numero("Duração em segundos: ")

    while duracao <= 0:
        duracao = ler_numero(
            "A duração precisa ser maior que 0: "
        )

    return titulo, artista, duracao


def main():
    playlist = Playlist()

    playlist.adicionar("Café das Sete", "Os Atrasados", 185)
    playlist.adicionar("Ônibus Lotado", "Banda Catraca", 210)
    playlist.adicionar("Véspera de Prova", "Lia Ramos", 242)

    while True:
        print("\n===== PLAYLIST DO INTERVALO =====")
        print("1 - Adicionar música no final")
        print("2 - Inserir em uma posição")
        print("3 - Remover música")
        print("4 - Buscar música")
        print("5 - Listar playlist")
        print("6 - Tocar próxima")
        print("7 - Voltar música")
        print("8 - Mover música")
        print("0 - Sair")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            playlist.adicionar(*ler_dados())
            print("Música adicionada!")

        elif opcao == "2":
            dados = ler_dados()
            posicao = ler_numero("Posição: ")

            if playlist.inserir(*dados, posicao):
                print("Música inserida!")
            else:
                print("Posição inválida.")

        elif opcao == "3":
            if playlist.remover(ler_texto("Título: ")):
                print("Música removida.")
            else:
                print("Música não encontrada.")

        elif opcao == "4":
            no, posicao = playlist.buscar(
                ler_texto("Título: ")
            )

            if no is None:
                print("Música não encontrada.")
            else:
                print(f"Posição {posicao}: {no.texto()}")

        elif opcao == "5":
            playlist.listar()

        elif opcao == "6" or opcao == "7":
            musica = (
                playlist.proxima()
                if opcao == "6"
                else playlist.voltar()
            )

            if musica is None:
                print("A playlist está vazia.")
            else:
                print("Tocando:", musica.texto())

        elif opcao == "8":
            titulo = ler_texto("Título: ")
            posicao = ler_numero("Nova posição: ")

            if playlist.mover(titulo, posicao):
                print("Música movida.")
            else:
                print(
                    "Música não encontrada ou posição inválida."
                )

        elif opcao == "0":
            print("Até mais!")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
