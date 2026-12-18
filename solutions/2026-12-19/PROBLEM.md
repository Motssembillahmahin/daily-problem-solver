# Problem: How to run a Python script with ansible-playbook?

**Date:** 2026-12-19

**Source:** Stack Overflow

**Category:** productivity

**Why Selected:** Trending problem in productivity category

## Description

I want to print result in ansible-playbook but not working. python script: #!/usr/bin/python3 import time while True: print("I'm alive") time.sleep(5) deploy_python_script.yml: connection: local become: true vars: python_script_src: /home/ubuntu/scripts/python_script.py python_script_dest: /opt/web_service/python_script.py python_script_mode: "0755" python_interpreter: /usr/bin/python3 tasks: - name: Ensure destination directory exists file: path: /opt/web_service state: directory mode: "0755" -

## Original URL

https://stackoverflow.com/questions/78107707/how-to-run-a-python-script-with-ansible-playbook
