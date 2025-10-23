# Ejercicios SOX

## Inico de proyecto


- Como hacer un arbol:

```bash
mkdir documentacio projectes logs
cd documentacio
touch informe.txt manual.pdf
cd ..
cd projectes
mkdir projecte1 projecte2 projecte3
touch notices.txt
cd projecte1
touch index.html styles.css script.js
cd ..
cd projecte2
touch readme.md code.py 
cd ../..
cd logs
touch servidor.log error.log
```

## Parte 1


1. Listar el contenido del directorio projectes/. 

```bash
ls -l  /home/daniela/projectes
```

2. Mostrar el directorio actual. 
```bash
pwd 
```

3.  Cambiar al directorio projecte1. 
```bash
cd ~/projectes/projecte1
```

4. Copiar el archivo index.html de proyecto1 a proyecto2 . 
```bash
cp /home/daniela/projectes/projecte1/index.html /home/daniela/projectes/projecte2/
```

5. Borrar el archivo script.js de proyecte1 . 
```bash
rm /home/daniela/projectes/projecte1/script.js
```

6. Mover el archivo readme.md de projecte2 a projecte3 . 
```bash
mv /home/daniela/projectes/projecte2/readme.md /home/daniela/projectes/projecte3/
```

7. Ver el contenido del archivo informe.txt en el directorio documentacio . 
```bash
cat documentacio/informe.txt
```

8. Consultar el manual de la orden cd . 
```bash
help cd
```
9. Buscar la palabra "error" en el archivo servidor.log dentro de logs .
```bash
grep "error" logs/servidor.log
```

10. Mostrar el contenido del archivo servidor.log en forma de pantallas (usando more ). 
```bash
more logs/servidor.log
```
11. Mostrar las últimas 10 líneas del archivo servidor.log . 
```bash
tail servidor.log
```

12. Buscar todos los archivos .txt en el directorio /home/usuari.
```bash
find /home/daniela -type f -name "*.txt"
```

13. Contar las palabras, líneas y caracteres del archivo noticies.txt . 
```bash
wc /home/daniela/projectes/notices.txt
```
14. Redirigir la salida de la lista de directorios ( ls ) a un archivo directoriOut.txt . 
```bash
ls > directoriOut.txt
```
15. Agregar el mensaje "Nuevo cambio realizado" al final del archivo servidor.log . 
```bash
echo "Nuevo cambio realizado" >> servidor.log
```

## Parte 2
- A continuación consigue crear y ejecutar el siguiente script: 
```bash
#!/bin/bash

mkdir -p /home/daniela/projectes/projecte4
mkdir -p /home/daniela/documentacio/backup
mkdir -p /home/daniela/logs
echo "Contenido generado por el script" > /home/daniela/projectes/projecte4/nota.txt
echo "Nuevo código generado para el proyecto" > /home/daniela/projectes/projecte4/codigo.py
echo "Error fatal: archivo no encontrado" > /home/daniela/logs/error.log
echo "Servidor funcionando correctamente" >> /home/daniela/logs/servidor.log
echo "Actualizando contenido de archivos existentes..."
mkdir -p /home/daniela/documentacio
echo "Este es un informe actualizado sobre el proyecto." > /home/daniela/documentacio/informe.txt
echo "Versión 2.0 de la documentación del proyecto" > /home/daniela/documentacio/manual.pdf
mv /home/daniela/projectes/projecte2/code.py /home/daniela/projectes/projecte3/ 2>/dev/null
mv /home/daniela/projectes/projecte3/noticies.txt /home/daniela/projectes/projecte3/noticias_actualizadas.txt 2>/dev/null
cp /home/daniela/projectes/projecte4/codigo.py /home/daniela/projectes/projecte2/
rm /home/daniela/projectes/projecte1/script.js 2>/dev/null
echo "Nuevo log generado por el script." >> /home/daniela/logs/servidor.log
touch /home/daniela/projectes/projecte4/archivo_vacio.txt
```

## Parte 3
1. Listar toda la estructura de /home/usuari en formato árbol.
 ```bash
tree /home/daniela
  ```
2. Entrar en projecte4 y crear un archivo readme.md con un texto de bienvenida. 
```bash
 cd /home/daniela/projectes/projecte4
echo "¡Bienvenido al proyecto 4!" > /home/daniela/projectes/projecte4/readme.md
  ```
3. Mostrar únicamente los archivos .py que hay en projectes/. 
```bash
 find /home/daniela/projectes -maxdepth 1 -name "*.py"
```
4. Ver el contenido de nota.txt en projecte4. 
```bash
 cat /home/daniela/projectes/projecte4/nota.txt
```
5. Mostrar qué cambios añadió el script en codigo.py dentro de projecte4. 
```bash
 cat /home/daniela/projectes/projecte4/codigo.py
 ```
6. Confirmar que code.py ya no está en projecte2 y ahora aparece en projecte3. 
```bash
ls /home/daniela/projectes/projecte2/code.py
ls /home/daniela/projectes/projecte3/code.py
```
7. Listar todos los archivos .txt dentro de projectes/ e indicar cuál fue renombrado por el script. 
```bash
find /home/daniela/projectes -name "*.txt"
```
8. Ver el contenido actual de informe.txt en documentacio. 
```bash
cat /home/daniela/documentacio/informe.txt
```
9. Mostrar qué texto contiene ahora manual.pdf. 
```bash
cat /home/daniela/documentacio/manual.pdf
```
10. Añadir la línea “Verificado por el alumno” al final de servidor.log. 
```bash
echo "Verificado por el alumno" >> /home/daniela/logs/servidor.log
```
11. Mostrar únicamente el mensaje escrito por el script en error.log. 
```bash
cat /home/daniela/logs/error.log
```
12. Crear una copia de seguridad de servidor.log dentro de documentacio/backup/. 
```bash
cp /home/daniela/logs/servidor.log /home/daniela/documentacio/backup/servidor.log.bak
```
13. Renombrar archivo_vacio.txt de projecte4 a sin_contenido.txt. 
```bash
mv /home/daniela/projectes/projecte4/archivo_vacio.txt /home/daniela/projectes/projecte4/sin_contenido.txt
```
14. Contar cuántos archivos .log hay en la carpeta logs/. 
```bash
find /home/daniela/logs -name "*.log" | wc -l
```
15. Comprimir todo el directorio projecte4 en un archivo projecte4.tar.gz.
```bash
 tar -czvf /home/daniela/projectes/projecte4.tar.gz -C /home/daniela/projectes projecte4
  ```