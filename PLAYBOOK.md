# Monte seu próprio painel de evidências

Você vai criar uma página que funciona offline, com números que podem ser revistos quando a fonte mudar. O mesmo processo vale para outros assuntos que tenham dados públicos.

```text
Fontes originais → dados.json → gerador Python → painel HTML
                        ↓                         ↓
                    validação                 folha de checagem
```

## Antes de começar

Tenha Python 3.10 ou posterior, Git, um navegador e uma pasta vazia. Python usa a biblioteca padrão. O painel é gratuito e os arquivos podem ser usados offline. A consulta às fontes pede internet. Veja os passos e testes na cópia original antes de trocar os dados.

## Árvore final

```text
kit/
  dados.json     Indicadores, datas, fontes e limites.
  gerar.py       Valida dados e monta os cartões.
  modelo.html    Estrutura e estilos, com filtro integrado.
  index.html     Painel gerado que pode ser aberto diretamente.
  folha.html     Ficha de checagem pronta para preencher e imprimir.
testes/
  test_kit.py    Confere os dados e a página gerada.
```

## 1. Comece pelos dados

Da pasta vazia, crie a estrutura e copie a série oficial de exemplo. Os arquivos de implementação em `referencia/` servem para comparar o que você escreveu a cada etapa.

```bash
git clone https://github.com/inematds/ia-e-a-economia referencia
mkdir -p meu-painel/kit meu-painel/testes
cp referencia/kit/dados.json meu-painel/kit/
cd meu-painel
python3 -m json.tool kit/dados.json > /dev/null
```

O último comando deve sair com código 0. Em `dados.json`, cada item tem uma chave estável, um tema, uma medida e campos para decidir como ler. Se mudar a medida, registre o período e a fonte no mesmo item.

## 2. Defina os indicadores

Abra `kit/dados.json` no editor. Guarde o valor com a unidade, o período e o tipo de evidência. Em `recorte`, explique onde e em quem o número foi medido. Em `limite`, escreva uma conclusão tentadora que o número sozinho não sustenta. Use o endereço HTTPS da página ou do documento original.

Se quiser ajuda de um agente, cole em uma conversa:

> Leia meu arquivo kit/dados.json e abra cada documento citado. Verifique o número, período, unidade, universo e método publicado. Devolva uma tabela de divergências com as páginas ou seções onde conferiu. Mantenha estimativas distintas de medições. Peça meu sim antes de editar.

O exemplo usa quatro temas. Para mudar de assunto, ajuste os temas em `kit/gerar.py` e os botões em `kit/modelo.html`. Atualize os testes para refletir o novo conjunto, mantendo a checagem de cada valor. Mantenha os limites claros e a mesma definição em cada comparação.

## 3. Valide a fonte antes de gerar

Crie `kit/gerar.py`. Leia a lista com `json.loads` e confirme a presença de valor, data, fonte, descrição do grupo e limite. Em um conjunto que usa os mesmos filtros do original, aceite apenas Exposição, Adoção, Produtividade e Renda. Use `urlsplit` para rejeitar endereços que não usem HTTPS. Use um conjunto de IDs para detectar repetições. Implemente uma checagem por etapa e compare seu código com a função `validar` em `../referencia/kit/gerar.py`.

Conferência intermediária: faça a chamada de validação com os dados iniciais e imprima a quantidade. `python3 kit/gerar.py` deve contar seis fichas. Troque temporariamente a URL de uma delas por `sem-fonte`. A validação deve indicar a ficha inválida. Restaure o link original.

## 4. Ligue os dados à página e teste o filtro

Crie `kit/modelo.html`. Ponha um recipiente para os cartões e a marca `<!-- indicadores -->` dentro dele. Para cada ficha, monte um elemento `article` com `data-tema`, título, valor, recorte, limite e ligação para a fonte. Escape os textos antes de inseri-los com `html.escape`. Use a função `montar` de `../referencia/kit/gerar.py` como referência. Ao gerar, substitua a marca pelo conjunto de cartões e grave `kit/index.html`.

Escreva um botão para cada tema seguindo o trecho `nav#filtros` em `../referencia/kit/modelo.html`. Faça o botão chamar a função que ativa `hidden` nos cartões com outro tema. Atualize `aria-pressed` e o texto com a quantidade de cartões visíveis. Abra `kit/index.html`: na cópia inicial, Todos mostra seis cartões e Adoção mostra dois.

## 5. Crie a folha e refaça os testes

Em `kit/folha.html`, coloque cinco campos: frase, fonte, recorte, classificação e conclusão. Associe cada rótulo ao campo com `for` e adicione um botão que chame `window.print()`. Confira um caso antes de continuar: preencha os campos e abra a prévia de impressão. Use o arquivo `../referencia/kit/folha.html` para comparar os exemplos.

Adapte `../referencia/testes/test_kit.py` à sua implementação. Confira a geração de formas válidas, um registro sem fonte ou sem limite, identificadores repetidos e escape dos valores. Se reproduziu o gerador de referência, este comando copia a suíte já compatível:

```bash
cp ../referencia/testes/test_kit.py testes/
python3 kit/gerar.py
python3 -m unittest discover -s testes
```

Com a cópia inicial, a geração informa seis fichas e a suíte termina com sete testes e `OK`.

## Rotina de atualização

Use a data de publicação das séries para escolher quando voltar à fonte. Nenhum temporizador é necessário. Da próxima vez, compare o período e a metodologia, atualize os números e repita os passos 3 a 5. A saída dos testes é o registro mínimo da rodada.

## Se um teste falhar

Se o painel não for reproduzível, gere de novo e confira o diff do HTML. Se a validação indicar fonte inválida, abra a publicação oficial e ajuste o endereço. Se o teste do valor falhar após uma atualização intencional, confira a fonte e atualize a expectativa com o novo valor. Se o recorte tiver mudado, registre a quebra de comparabilidade.

## Adapte para outro assunto

Troque os indicadores por um conjunto com o qual você trabalha. Mantenha a folha. O último campo obriga a reescrever a frase de acordo com a evidência encontrada.
