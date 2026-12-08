import sys,types,pathlib
sys.modules['readline']=types.ModuleType('readline')
import pytest
b=pathlib.Path(__file__).resolve().parents[1]
raise SystemExit(pytest.main([str(b/'tests'),'-q',f'--junitxml={b}/02_reference_tests/pytest.xml','-o',f'cache_dir={b}/02_reference_tests/pytest_cache']))
