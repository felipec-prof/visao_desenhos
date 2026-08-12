# Desenhos com visão computacional
### Como funciona:

Com os seus dedos, você poderá criar desenhos na tela.
Juntar o dedo polegar e indicador da mão direita, deixa você desenhar na tela com o dedo indicador da mão esquerda.
Juntar o polegar e o dedo médio da mão direita, apaga todos os desenhos da tela.

<img width="480" height="292" alt="20260812-1722-28 8238780-ezgif com-resize" src="https://github.com/user-attachments/assets/650074d5-fa96-49c9-b057-3dcb566241e4" />

### Como rodar:
- Baixe os dois arquivos do repositório, e os coloque na mesma pasta.
- Caso esteja usando mais de uma webcam, você pode alterar qual quer usar na variável "camera"
  - camera = cv2.VideoCapture(0) - Mude o "0" para "1" caso queira usar uma outra camera conectada ao computador.
- É possível fechar o programa com a tecla "esc".

### Observações:

- O mediapipe, a biblioteca que faz o reconhecimento de mãos, funciona melhor quando:
  - As mãos estão completamente na tela (sem saírem para fora da borda);
  - As mãos estão mais abertas;
  - O local tem uma iluminação adequada (nem muito claro ou muito escuro).
- Resultados podem variar dependendo da qualidade da câmera usada.

### Requisitos:
- OpenCV
  - pip install opencv-python
- Mediapipe
  - pip install -q mediapipe
