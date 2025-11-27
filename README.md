# ASCII Dataset & Hash Generator

Este proyecto genera datasets masivos de combinaciones ASCII de 7 bits y produce archivos paralelos con hashes calculados mediante funciones configurables.

## 🚀 Características

- Generación multiproceso
- Reanudación automática si el proceso se detiene
- Archivo principal y archivos paralelos de hashes
- Configuración flexible: funciones hash, cadenas, iteraciones
- Hashes definidos en `hash.py`
- Configuración en `config.json`

---

## 📦 Instalación

```bash
git clone <repo>
cd ascii_dataset_generator
pip install -r requirements.txt
```

(No requiere dependencias externas; solo usa hashlib.)

---

## ⚙️ Configuración (`config.json`)

```json
{
    "hashes": [
        "sha256",
        "blake2b",
        "sha3_256",
        { "chain": ["blake2b", "sha3_256"] },
        { "iter": "sha256", "count": 1000 },
        { "iter_chain": ["sha256", "sha3_256"], "count": 500 }
    ]
}
```

---

## ▶️ Uso

Ejecutar el generador:

```bash
python3 generator.py
```

Se crean archivos:

```
dataset_part_000.txt
dataset_part_000.sha256.txt
dataset_part_000.blake2b.txt
...
```

Cada proceso genera una parte del dataset.

---

## ♻️ Reanudación automática

Si la ejecución se detiene:

- Al reiniciar, el programa detecta el *último registro completo*
- Continúa desde ese punto
- Los archivos hash también se reanudan correctamente

---

## 📚 hash.py

Contiene todas las funciones hash disponibles y manejadores para cadenas e iteraciones.

---

## 🧩 Estructura del proyecto

```
ascii_dataset_generator/
 ├─ generator.py
 ├─ hash.py
 ├─ config.json
 ├─ README.md
```

---

## 📝 Licencia

MIT.  
Puedes modificar y usar libremente.
