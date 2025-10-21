from enum import IntEnum
import subprocess, os
from semver.logger import logging, logger, console_logger


try: 
    from configparser import ConfigParser
except ImportError:
    # Python < 3
    from ConfigParser import ConfigParser

def bump_version(version, index=2, tag_repo = True, update_files=True):
    v = version.split('.')

    # Bump version
    v[index] = str(int(v[index]) + 1)

    # Reset subversions
    i = len(v) - 1
    while i > index:
        v[i] = '0'
        i = i - 1

    # Get new version
    new_version = '.'.join(v)

    # Tag new version
    if tag_repo and version != new_version:
        p = subprocess.Popen(['git', 'tag', new_version], cwd='.')
        p.wait()
    
    # Update local files
    if update_files:
        update_file_version(new_version, version)

    return new_version

def update_file_version(new_version, version='0.0.0'):
    """TODO: Implement this function"""
    pass

def process_config_string(cfg_string, new_version, version):
    """TODO: Implement this function"""
    pass