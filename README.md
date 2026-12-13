# Juego del Ahorcado en Python

**Proyecto integrador de la asignatura Lógica de Programación**  
**Integrante:** Sofia Almeida  
**Fecha:** 12 de diciembre de 2026

## 1. Descripción del proyecto

Este proyecto consiste en un Juego del Ahorcado creado en Python. Una persona juega contra el computador: el programa escoge al azar el nombre de una fruta y el jugador debe descubrirla ingresando letras. Tiene un máximo de seis intentos incorrectos.

## 2. Objetivo

Poner en práctica lo aprendido en Lógica de Programación mediante un juego sencillo que utiliza instrucciones, decisiones y repeticiones para resolver una actividad de entretenimiento y aprendizaje.

## 3. ¿Cómo funciona?

1. El computador selecciona una fruta al azar.
2. El juego muestra la palabra con sus letras ocultas.
3. El jugador ingresa una letra.
4. Si la letra está en la palabra, se muestra en su lugar.
5. Si la letra no está en la palabra, se descuenta un intento.
6. El juego también avisa si se ingresa algo que no sea una sola letra o si se repite una letra.
7. La partida termina cuando se descubre la fruta o se terminan los seis intentos.

## 4. Herramientas utilizadas

- **Python 3:** lenguaje utilizado para crear el juego.
- **Visual Studio Code:** programa utilizado para escribir y ejecutar el código.
- **GitHub:** sitio utilizado para guardar y organizar los archivos del proyecto.

## 5. Cómo ejecutar el juego

1. Descargar este repositorio en el computador.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Abrir la terminal.
4. Escribir el siguiente comando:

```bash
python codigo/ahorcado.py
```

En Windows también se puede probar:

```bash
py codigo/ahorcado.py
```

Es necesario tener Python 3 instalado.

## 6. Diagramas del proyecto

En la carpeta `diagramas` se encuentran los dibujos que ayudan a explicar cómo funciona el juego:

- **Diagrama de flujo:** muestra los pasos de la partida y las decisiones que toma el programa.
- **Diagrama de casos de uso:** muestra lo que puede hacer el jugador al utilizar el juego.
- **Diagrama de arquitectura:** muestra de forma sencilla cómo se relacionan el jugador, la entrada y salida de información, la lógica del juego y los datos.

## 7. Organización de los archivos

```text
juego-del-ahorcado/
├── codigo/
│   └── ahorcado.py
├── diagramas/
│   ├── Diagrama-de-flujo-ahorcado.png
│   ├── Diagrama-casos-de-uso.png
│   └── Diagrama-arquitectura.png
├── documentacion/
│   └── Informe_Proyecto_Integrador_Juego_del_Ahorcado_FINAL.pdf
├── presentacion/
│   ├── Presentacion_Proyecto_Integrador_Juego_del_Ahorcado_FINAL.pdf
│   └── Presentacion_Proyecto_Integrador_Juego_del_Ahorcado_FINAL.pptx
├── video/
│   └── Video explivativo Proyecto (1).mp4
└── README.md
```

## 8. Relación con la asignatura

Para realizar el juego se utilizaron variables, una lista de frutas, la selección aleatoria de una palabra, instrucciones para recibir y mostrar información, decisiones y ciclos. También se organizaron los archivos y se utilizó GitHub para guardar el avance del proyecto.

## 9. Impacto de la tecnología

El juego es un ejemplo sencillo de cómo la programación puede convertir una idea en una herramienta interactiva. Puede utilizarse para entretenerse y practicar vocabulario. En el futuro se podrían agregar más categorías, niveles de dificultad y una pantalla con botones para jugar.

## 10. Archivos de la entrega

- [Informe del proyecto (PDF)](documentacion/Informe_Proyecto_Integrador_Juego_del_Ahorcado_FINAL.pdf)
- [Presentación para visualizar (PDF)](presentacion/Presentacion_Proyecto_Integrador_Juego_del_Ahorcado_FINAL.pdf)
- [Presentación editable (PowerPoint)](presentacion/Presentacion_Proyecto_Integrador_Juego_del_Ahorcado_FINAL.pptx)
- [Video demostrativo (MP4)](video/Video%20explivativo%20Proyecto%20%281%29.mp4)

## 11. Repositorio

https://github.com/sofiuide/juego-del-ahorcado
