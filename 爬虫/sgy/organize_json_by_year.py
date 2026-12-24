# -*- coding: utf-8 -*-
"""
@author: sunliguo
@contact: QQ376440229
@Created on: 2025/8/15 7:49
"""
import os
import json
import time
import shutil
from datetime import datetime


def organize_files_by_year2(input_dir, output_base_dir):
    """
    按照checkdate的年份整理JSON文件

    :param input_dir: 包含原始JSON文件的目录
    :param output_base_dir: 输出文件的基础目录
    """
    # 确保输出目录存在
    if not os.path.exists(output_base_dir):
        os.makedirs(output_base_dir)

    # 遍历输入目录中的所有文件
    for filename in os.listdir(input_dir):
        if filename.endswith('.txt'):
            filepath = os.path.join(input_dir, filename)

            try:
                # 读取JSON文件
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                # 检查是否有data字段且不为空
                if 'data' in data and data['data'] and len(data['data']) > 0:
                    # 获取第一个数据项的checkdate
                    checkdate_str = data['data'][0].get('CHECKDATE', '')

                    if checkdate_str:
                        # 解析日期获取年份
                        checkdate = datetime.strptime(checkdate_str, '%Y-%m-%d')
                        year = str(checkdate.year)

                        # 创建年份目录
                        year_dir = os.path.join(output_base_dir, year)
                        if not os.path.exists(year_dir):
                            os.makedirs(year_dir)

                        # 移动文件到对应年份目录
                        new_filepath = os.path.join(year_dir, filename)
                        with open(new_filepath, 'w', encoding='utf-8') as f:
                            json.dump(data, f, ensure_ascii=False, indent=2)

                        print(f"Moved {filename} to {year_dir}")
                    else:
                        print(f"No CHECKDATE found in {filename}")
                else:
                    print(f"No data in {filename}")

            except Exception as e:
                print(f"Error processing {filename}: {str(e)}")


def organize_files_by_year(input_dir, output_base_dir):
    """
    按照checkdate的年份整理JSON文件（支持多级目录）

    :param input_dir: 包含原始JSON文件的目录（可能有多级子目录）
    :param output_base_dir: 输出文件的基础目录
    """
    # 确保输出目录存在
    if not os.path.exists(output_base_dir):
        os.makedirs(output_base_dir)

    # 递归获取所有JSON文件
    json_files = []
    for root, _, files in os.walk(input_dir):
        for file in files:
            if file.endswith('.txt'):
                json_files.append(os.path.join(root, file))

    total_files = len(json_files)

    if total_files == 0:
        print("没有找到JSON文件！")
        return

    print(f"开始处理 {total_files} 个文件...")
    start_time = time.time()
    processed = 0
    errors = 0

    for i, filepath in enumerate(json_files, 1):
        try:
            # 显示进度
            progress = i / total_files * 100
            elapsed = time.time() - start_time
            files_per_sec = i / elapsed if elapsed > 0 else 0

            print(f"\r处理进度: {i}/{total_files} ({progress:.1f}%) | "
                  f"速度: {files_per_sec:.1f} 文件/秒 | "
                  f"已用时间: {elapsed:.1f}秒 | "
                  f"错误: {errors}", end="", flush=True)

            # 读取JSON文件
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # 检查是否有data字段且不为空
            if 'data' in data and data['data'] and len(data['data']) > 0:
                # 获取第一个数据项的checkdate
                checkdate_str = data['data'][0].get('CHECKDATE', '')

                if checkdate_str:
                    # 解析日期获取年份
                    checkdate = datetime.strptime(checkdate_str, '%Y-%m-%d')
                    year = str(checkdate.year)

                    # 创建年份目录
                    year_dir = os.path.join(output_base_dir, year)
                    if not os.path.exists(year_dir):
                        os.makedirs(year_dir)

                    # 获取原始相对路径（保持子目录结构）
                    rel_path = os.path.relpath(filepath, input_dir)
                    # 创建对应的子目录结构
                    new_dir = os.path.join(year_dir, os.path.dirname(rel_path))
                    if not os.path.exists(new_dir):
                        os.makedirs(new_dir)

                    # 移动文件到对应年份目录（保持原有子目录结构）
                    new_filepath = os.path.join(new_dir, os.path.basename(filepath))
                    shutil.move(filepath, new_filepath)
                    processed += 1
                else:
                    print(f"\n警告: {filepath} 中没有CHECKDATE字段")
                    errors += 1
            else:
                print(f"\n警告: {filepath} 中没有有效数据")
                errors += 1

        except json.JSONDecodeError:
            print(f"\n错误: {filepath} 不是有效的JSON文件")
            errors += 1
        except Exception as e:
            print(f"\n错误: 处理 {filepath} 时发生异常 - {str(e)}")
            errors += 1

    # 最终统计
    end_time = time.time()
    total_time = end_time - start_time
    print(f"\n\n处理完成！")
    print(f"总文件数: {total_files}")
    print(f"成功处理: {processed}")
    print(f"错误数量: {errors}")
    print(f"总用时: {total_time:.2f}秒")
    print(f"平均速度: {total_files / total_time:.2f} 文件/秒")


# 使用示例
if __name__ == '__main__':
    input_directory = '/home/sunliguo/sgy/jiankang/hisInformation'  # 替换为你的JSON文件目录
    output_directory = '/home/sunliguo/sgy/jiankang/hisInformation-year'  # 替换为你想保存整理后文件的目录

    organize_files_by_year(input_directory, output_directory)