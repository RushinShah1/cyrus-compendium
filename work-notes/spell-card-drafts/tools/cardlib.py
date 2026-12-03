def c(name, r, g, summary, text, change='', flag='', ruling='', drop=''):
    if ruling and not flag:
        flag = 'Ruling needed: ' + ruling
    return dict(name=name, r=r, g=g, summary=summary, text=text, change=change, flag=flag, ruling=ruling, drop=drop)
