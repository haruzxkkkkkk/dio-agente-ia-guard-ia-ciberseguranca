import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def carregar(nome, arquivo):
    spec = importlib.util.spec_from_file_location(nome, ROOT / "examples" / arquivo)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


class LoginRegressionTests(unittest.TestCase):
    def test_login_legitimo_funciona_nas_duas_versoes(self):
        for nome, arquivo in (
            ("vulneravel", "app.py"),
            ("corrigido", "app_corrigido.py"),
        ):
            with self.subTest(versao=nome):
                modulo = carregar(nome, arquivo)
                banco = modulo.criar_banco()
                self.assertTrue(modulo.autenticar(banco, "aluno", "senha-de-teste"))

    def test_senha_incorreta_e_rejeitada_nas_duas_versoes(self):
        for nome, arquivo in (
            ("vulneravel", "app.py"),
            ("corrigido", "app_corrigido.py"),
        ):
            with self.subTest(versao=nome):
                modulo = carregar(nome, arquivo)
                banco = modulo.criar_banco()
                self.assertFalse(modulo.autenticar(banco, "aluno", "senha-incorreta"))

    def test_correcao_usa_parametros_separados(self):
        codigo = (ROOT / "examples" / "app_corrigido.py").read_text()
        self.assertIn("WHERE usuario = ? AND senha = ?", codigo)
        self.assertIn("(usuario, senha)", codigo)


if __name__ == "__main__":
    unittest.main()
