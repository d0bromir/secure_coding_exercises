#!/bin/bash


pip install pytest
pip install pip-audit
pip-audit -r vulnerable/task10/requirements.txt
pip-audit -r fixed/task10/requirements.txt
