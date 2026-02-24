#!/bin/bash

# Nombre del comando
CMD_NAME="sta"

# Ruta destino (puedes usar ~/bin si no quieres permisos de superusuario)
DEST="/usr/local/bin"

# Dar permisos de ejecución
chmod +x $CMD_NAME.py

# Copiar al destino con el nombre de comando
sudo cp $CMD_NAME.py "$DEST/$CMD_NAME"

echo "Instalado como comando '$CMD_NAME'. Asegúrate de que $DEST esté en tu PATH."
