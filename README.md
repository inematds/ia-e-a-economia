# Dado ou Palpite · IA e a economia

[![Dado ou Palpite](guia/assets/banner.jpg)](https://inematds.github.io/ia-e-a-economia/guia/)

[Português](README.md) · [English](README.en.md) · [Español](README.es.md)

## O que é

Você lê que a IA vai mudar o emprego, mas quer saber de onde veio a informação. Dado ou Palpite é um kit gratuito com indicadores de trabalho, uso de IA, produtividade e renda. Para cada número, veja a fonte, o período, quem entrou na conta e o limite da evidência. A folha ajuda você a conferir uma frase em poucos passos. Basta abrir no navegador.

🎬 Vídeo: [A IA vai tirar empregos? Separe tarefa de vaga antes de acreditar](https://www.youtube.com/watch?v=I-Ou-apPYCQ)

🎬 Short: [Confira os números da IA antes de acreditar neles](https://www.youtube.com/watch?v=rnZA9WZfNEw)

🎬 Short: [15% a mais de quê? O que o estudo de IA mediu de verdade](https://www.youtube.com/watch?v=uM8MEq5eIK4)

🎬 Short: [1 em 4 vai perder o emprego para a IA? O que o número mede](https://www.youtube.com/watch?v=iWEzgGdGvuc)

[Abrir o guia](https://inematds.github.io/ia-e-a-economia/guia/) · [Usar o painel](https://inematds.github.io/ia-e-a-economia/kit/) · [Preencher a folha](https://inematds.github.io/ia-e-a-economia/kit/folha.html) · [Construir do zero](PLAYBOOK.md)

## Peça para a sua IA

Copie o [pedido](PEDIDO.md) se quiser ajuda para conferir uma frase. Você também pode preencher a folha por conta própria.

## Quanto custa

Nada: o guia e o kit são gratuitos, e o painel e a folha funcionam no navegador sem IA e sem cobrança por uso. Só se você quiser ajuda da sua IA para conferir uma frase é que usa a conta que já tem nela. Se for um plano pago, confira o preço no site oficial.

- **🧠 IA:** Opcional. Com o pedido pronto do kit, ela ajuda a achar a fonte, classificar a frase e propor uma conclusão. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O painel, os filtros e a folha rodam no navegador, até offline. O gerador e os testes rodam em Python no seu computador. Nada disso gasta IA.

## O que vem no kit

Este kit serve para você conferir o que sustentam os números sobre IA e economia.

- **Painel local.** Filtre seis indicadores por assunto e abra a fonte quando precisar.
- **Folha Dado ou Palpite.** Registre uma afirmação, classifique a evidência e imprima a ficha.
- **Dados atualizáveis.** Use o JSON para corrigir, atualizar ou adaptar os indicadores.
- **Playbook.** Refaça o painel com um tema diferente.
- **Testes.** Confira consistência dos arquivos, fontes registradas e geração do painel.

## Instalação técnica

Abra `kit/index.html` e `kit/folha.html` no navegador. As duas páginas funcionam offline. Para regenerar, use Python 3.10 ou posterior, somente a biblioteca padrão.

```bash
git clone https://github.com/inematds/ia-e-a-economia
cd ia-e-a-economia
python3 kit/gerar.py
python3 -m unittest discover -s testes
```

Os dados estão em `kit/dados.json`. O gerador valida os campos e insere os cartões no HTML de `kit/modelo.html`. Os links abrem somente quando acionados. A folha fica na memória da página até você sair. Imprima ou salve em PDF se quiser guardar.

## O processo, do início ao fim

| Passo | Ação | Quem faz |
|---|---|---|
| 1 | Abra os links de `kit/dados.json` e confira número, período e universo | Você |
| 2 | Edite o JSON com o dado atualizado e explique o alcance da fonte | Você |
| 3 | Execute `python3 kit/gerar.py` | Script |
| 4 | Execute `python3 -m unittest discover -s testes` | Script |
| 5 | Abra `kit/index.html` e `kit/folha.html`, filtre e preencha um exemplo | Você |
| 6 | Use `git commit` e `git push` para publicar no seu GitHub Pages, se desejar | Você |

**Três visões.** A trilha está no guia, a construção no [Playbook](PLAYBOOK.md) e o kit funcional em [kit/](kit/).

## Fontes e leitura dos dados

Na OIT, exposição é uma estimativa sobre o que a IA generativa pode afetar nas tarefas. Na OCDE e no IBGE, uso de IA se refere ao conjunto de empresas que cada pesquisa cobre. O estudo de atendimento mede produtividade em uma implantação específica. A parcela da renda do trabalho é agregada. Cada indicador traz o link de origem e o contexto.

Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club). Código sob licença MIT.
