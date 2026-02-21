import os
import sys

# Tenta suprimir erros de carregamento de DLL e forçar o caminho
os.environ["PATH"] = r"C:\Windows\System32" + os.pathsep + os.environ["PATH"]

# Se você souber onde o torch está, você pode forçar o carregamento:
import ctypes
try:
    ctypes.CDLL('vcruntime140.dll')
    ctypes.CDLL('msvcp140.dll')
except Exception:
    pass


import os
import sys

# Desativa a aceleração de hardware do Qt que pode estar travando a DLL
os.environ["QT_QUICK_BACKEND"] = "software"
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

# Se o erro for de inicialização de DLL, isso ajuda a isolar o ambiente
if hasattr(os, 'add_dll_directory'):
    # Adiciona o caminho base das DLLs do sistema
    os.add_dll_directory(r"C:\Windows\System32")