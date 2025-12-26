import yaml


def read_yaml(file_path):
    case_infos = []
    with open(file_path, 'r', encoding='utf-8') as f:
        data = yaml.load(f, Loader=yaml.FullLoader)
    case_infos.append(data)
    return case_infos


if __name__ == '__main__':
    data = read_yaml('../../examples/web-case-yaml/study.yaml')
    print(data)
