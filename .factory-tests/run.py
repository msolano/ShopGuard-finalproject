"""Run from a reviewed local branch: python3 -I .factory-tests/run.py"""
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGE = 'python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76'
INPUTS = ['readme.md', 'secciones/0-ficha-del-proyecto.md', 'secciones/1-descripcion-general-del-producto.md', 'secciones/2-arquitectura-del-sistema.md', 'secciones/3-modelo-de-datos.md', 'secciones/4-especificaciones-de-la-api.md', 'secciones/5-historias-de-usuario.md', 'secciones/6-tickets-de-trabajo.md', 'secciones/7-pull-requests.md', '.factory-tests/check.py']


def main():
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work)
        folder.chmod(0o755)
        for path in INPUTS:
            source = ROOT / path
            if source.resolve() != source or not source.is_file():
                raise ValueError(path)
            text = source.read_text(encoding='utf-8-sig')
            out = folder / path
            out.parent.mkdir(parents=True, exist_ok=True)
            for parent in out.parents:
                if parent == folder:
                    break
                parent.chmod(0o755)
            out.write_text(text, encoding='utf8')
            out.chmod(0o644)
        subprocess.run(['docker','run','--pull=never','--rm','--network=none','--read-only',
            '--cap-drop=ALL','--security-opt=no-new-privileges','--user=65534:65534',
            '--memory=768m','--cpus=1','--pids-limit=128','--tmpfs=/tmp:rw,nosuid,nodev,size=256m',
            '-e','HOME=/tmp','-e','DOTNET_CLI_TELEMETRY_OPTOUT=1','-e','DOTNET_NOLOGO=1',
            '-e','DOTNET_PROCESSOR_COUNT=2','-e','DOTNET_CLI_HOME=/tmp','-v',str(folder)+':/data:ro',
            '-w','/data',IMAGE,'python','-I','-B','.factory-tests/check.py'],check=True,timeout=120)


if __name__=='__main__':
    main()
