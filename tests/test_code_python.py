# tests/test_code_python.py
# Requirement
# pytest
# pytest-cov

import os
import sys
import builtins
import math
import pytest

# Ajouter le dossier parent (projetPython) au PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import code_python


def test_bad_sum():
    # c est ignoré, Sonar verra le paramètre non utilisé, mais le test vérifie le résultat
    assert code_python.bad_sum(1, 2, 999) == 3


def test_dead_code_example_true():
    assert code_python.dead_code_example(True) is True


def test_dead_code_example_false():
    assert code_python.dead_code_example(False) is False


def test_compute_circle_area():
    god = code_python.GodObject()
    area = god.compute_circle_area(1)
    # aire du cercle de rayon 1 ≈ pi
    assert 3.1 < area < 3.2


def test_suspicious_float_comparison_true():
    assert code_python.suspicious_float_comparison(0.1) is True


def test_suspicious_float_comparison_false():
    # valeur clairement différente de 0.1 pour tomber dans le False
    assert code_python.suspicious_float_comparison(0.5) is False


def test_too_complex_condition_true_and_false(capsys):
    # Cas où la condition est vraie
    code_python.too_complex_condition(True, True, False, False, False)
    out_true = capsys.readouterr().out
    assert "Condition complexe vraie" in out_true

    # Cas où la condition est fausse
    code_python.too_complex_condition(False, False, False, False, False)
    out_false = capsys.readouterr().out
    assert "Condition complexe fausse" in out_false


def test_long_method_retries_and_ssl(capsys):
    # 1) use_ssl=True, retries>3
    code_python.long_method_with_many_responsibilities(
        user="u",
        password="p",
        host="localhost",
        port=3306,
        use_ssl=True,
        retries=5,
        debug=True,
    )

    # 2) retries entre 2 et 3
    code_python.long_method_with_many_responsibilities(
        user="u",
        password="p",
        host="localhost",
        port=3306,
        use_ssl=True,
        retries=2,
        debug=False,
    )

    # 3) retries <= 1 et use_ssl=False
    code_python.long_method_with_many_responsibilities(
        user="u",
        password="p",
        host="localhost",
        port=3306,
        use_ssl=False,
        retries=0,
        debug=False,
    )

    out = capsys.readouterr().out
    # On vérifie qu’on est passé par les différents messages
    assert "Using SSL" in out
    assert "Not using SSL" in out
    assert "Too many retries" in out
    assert "Some retries" in out
    assert "No retries" in out
    assert "Too many retries again" in out
    assert "Some retries again" in out
    assert "No retries again" in out


def test_long_method_exception_triggers_except(monkeypatch):
    # On force une exception dans le bloc try pour couvrir le except
    def boom(*args, **kwargs):
        raise RuntimeError("boom")

    # On monkeypatch le print global
    monkeypatch.setattr("builtins.print", boom)

    # L’appel ne doit pas remonter l’exception (except: pass)
    code_python.long_method_with_many_responsibilities(
        user="u",
        password="p",
        host="localhost",
        port=3306,
        use_ssl=True,
        retries=1,
        debug=False,
    )


def test_godobject_add_remove_and_logging(capsys):
    god = code_python.GodObject()

    # Ajout utilisateur nouveau
    god.add_user("alice")
    # Ajout dupliqué
    god.add_user("alice")
    # Suppression existante
    god.remove_user("alice")
    # Suppression inconnue
    god.remove_user("alice")

    # Logging
    god.bad_logging("Démarrage terminé")

    out = capsys.readouterr().out
    assert "Utilisateur déjà existant" in out
    assert "Utilisateur inconnu" in out
    assert "Démarrage terminé" in out


def test_deep_nested_if_branches(capsys):
    god = code_python.GodObject()

    god.deep_nested_if(True, True, True, True)
    out_true = capsys.readouterr().out
    assert "Tous vrais" in out_true

    god.deep_nested_if(True, True, True, False)
    out_false = capsys.readouterr().out
    assert "a,b,c vrais, d faux" in out_false

def test_main_covers_global_counter_and_flow(capsys):
    """
    Appel explicite de main() pour couvrir :
    - counter += 1
    - tous les appels à bad_sum / long_method_with_many_responsibilities / etc.
    - création de GodObject, add_user, bad_logging, deep_nested_if, etc.
    """
    code_python.main()
    out = capsys.readouterr().out

    # On vérifie juste que quelques traces attendues sont bien là,
    # ce qui prouve que le chemin principal a été parcouru.
    assert "Using SSL" in out
    assert "Too many retries again" in out
    assert "Démarrage terminé" in out