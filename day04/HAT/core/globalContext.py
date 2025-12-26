class g_context(object):
    _dic = {}  # 类属性，可以用于共享数据

    def set_dict(self, key, value):
        self._dic[key] = value

    def get_dict(self, key):
        return self._dic.get(key, None)
