import sys
import os
import time
import pytest
from importlib.metadata import version

from loguru import logger

@pytest.fixture(scope = "function", autouse = True)
def test_setup():
    logger.info('test')
    logger.info('----------------- test_setup() -------------------')


@pytest.fixture
def print_separator():
    logger.debug("\n=========================================================================")


def test_options(print_separator):
    """
    GIVEN
    WHEN 
    THEN
    """
    logger.info(f"START : {sys._getframe().f_code.co_name} / {version('fcops')}")
    cmd             = f'fcops_fos_rep_chf --version'
    logger.info(cmd)
    exit = os.system(cmd)
    assert(exit == 0)

    cmd             = f'fcops_fos_rep_chf --help'
    logger.info(cmd)
    exit = os.system(cmd)
    assert(exit == 0)

    logger.info(f"END : {sys._getframe().f_code.co_name} / {version('fcops')}")


def test_csv(print_separator):
    """
    GIVEN
    WHEN 
    THEN
    """
    logger.info(f"START : {sys._getframe().f_code.co_name} / {version('fcops')}")
    cmd             = f'fcops_fos_rep_chf -f csv test/data/FLX_OPER_REP__CHF___20261221T000000_20261222T000000_0001.xml'
    logger.info(cmd)
    exit = os.system(cmd)
    assert(exit == 0)
    logger.info(f"END : {sys._getframe().f_code.co_name} / {version('fcops')}")


def test_kml(print_separator):
    """
    GIVEN
    WHEN 
    THEN
    """
    logger.info(f"START : {sys._getframe().f_code.co_name} / {version('fcops')}")
    cmd             = f'fcops_fos_rep_chf -f kml test/data/FLX_OPER_REP__CHF___20261221T000000_20261222T000000_0001.xml --output FLX_OPER_REP__CHF___20261221T000000_20261222T000000_0001.kml'
    logger.info(cmd)
    exit = os.system(cmd)
    assert(exit == 0)
    logger.info(f"END : {sys._getframe().f_code.co_name} / {version('fcops')}")
