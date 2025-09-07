#!/usr/bin/env python3
"""
ProsRegNet简化版安装配置
基于深度学习的医学图像配准框架
"""

from setuptools import setup, find_packages
import os
import sys

# 读取版本信息
def get_version():
    version_file = os.path.join(os.path.dirname(__file__), 'src', '__init__.py')
    with open(version_file, 'r', encoding='utf-8') as f:
        for line in f:
            if line.startswith('__version__'):
                return line.split('=')[1].strip().strip('"').strip("'")
    return '1.0.0'

# 读取README文件
def get_long_description():
    readme_file = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_file):
        with open(readme_file, 'r', encoding='utf-8') as f:
            return f.read()
    return "简化版ProsRegNet - 基于深度学习的医学图像配准框架"

# 读取依赖列表
def get_requirements():
    requirements_file = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    requirements = []
    if os.path.exists(requirements_file):
        with open(requirements_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                # 跳过注释和空行
                if line and not line.startswith('#'):
                    # 跳过可选依赖
                    if not line.startswith('# '):
                        requirements.append(line)
    return requirements

# 检查Python版本
if sys.version_info < (3, 7):
    sys.exit('Python 3.7或更高版本是必需的')

setup(
    # 基本信息
    name='simplified-prosregnet',
    version=get_version(),
    description='简化版ProsRegNet - 基于深度学习的医学图像配准框架',
    long_description=get_long_description(),
    long_description_content_type='text/markdown',
    
    # 作者信息
    author='Simplified ProsRegNet Team',
    author_email='prosregnet@example.com',
    
    # 项目链接
    url='https://github.com/simplified-prosregnet/simplified-prosregnet',
    
    # 许可证
    license='MIT',
    
    # 分类信息
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Science/Research',
        'Intended Audience :: Healthcare Industry',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
        'Topic :: Scientific/Engineering :: Medical Science Apps.',
        'Topic :: Scientific/Engineering :: Image Processing',
    ],
    
    # 关键词
    keywords='medical imaging, image registration, deep learning, pytorch, prosregnet',
    
    # 包配置
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    
    # Python版本要求
    python_requires='>=3.7',
    
    # 依赖包
    install_requires=get_requirements(),
    
    # 额外依赖
    extras_require={
        'dev': [
            'pytest>=6.0.0',
            'pytest-cov>=2.10.0',
            'pytest-mock>=3.6.0',
            'coverage>=5.0.0',
            'flake8>=3.8.0',
            'black>=21.0.0',
            'isort>=5.0.0',
        ],
        'gpu': [
            'torch>=1.8.0+cu111',
            'torchvision>=0.9.0+cu111',
        ],
        'jupyter': [
            'jupyter>=1.0.0',
            'ipywidgets>=7.6.0',
        ],
        'tensorboard': [
            'tensorboard>=2.5.0',
        ],
        'wandb': [
            'wandb>=0.10.0',
        ],
    },
    
    # 包数据
    package_data={
        'simplified_prosregnet': [
            'config/*.yaml',
        ],
    },
    
    # 数据文件
    data_files=[
        ('config', ['config/default.yaml', 'config/linux_config.yaml']),
    ],
    
    # 入口点
    entry_points={
        'console_scripts': [
            'prosregnet-train=scripts.train:main',
            'prosregnet-inference=scripts.inference:main',
            'prosregnet-test=scripts.run_tests:main',
        ],
    },
    
    # 项目URL
    project_urls={
        'Bug Reports': 'https://github.com/simplified-prosregnet/simplified-prosregnet/issues',
        'Source': 'https://github.com/simplified-prosregnet/simplified-prosregnet',
        'Documentation': 'https://simplified-prosregnet.readthedocs.io/',
    },
    
    # 包含所有文件
    include_package_data=True,
    
    # ZIP安全
    zip_safe=False,
)