# Robot Sumo

Proyecto de robot sumo programado en MicroPython para Raspberry Pi Pico.

## Descripción

Robot sumo autónomo que utiliza sensores de línea y sensor ultrasónico HC-SR04 para detectar oponentes y mantenerse dentro del área de combate.

## Componentes

- **Motores**: Control de motores mediante PWM
- **Sensores**: Sensores de línea y sensor ultrasónico HC-SR04
- **LCD**: Pantalla LCD I2C para mostrar estado
- **Estrategia**: Lógica de combate y búsqueda de oponentes

## Archivos

- `main.py` - Punto de entrada principal
- `estrategia_sumo.py` - Lógica de combate
- `motores.py` - Control de motores
- `sensores.py` - Lectura de sensores
- `config.py` - Configuración de pines y parámetros
- `ldc.py` - Control de pantalla LCD

## Requisitos

- Raspberry Pi Pico
- MicroPython
- Librerías LCD I2C (`lcd_api.py` y `pico_i2c_lcd.py`)

## Configuración

Ajusta los pines y parámetros en `config.py` según tu hardware.

## Uso

Carga los archivos en tu Raspberry Pi Pico y ejecuta `main.py`.
