
STOICH = 14.7

def check_afr(afr):
    error = afr - STOICH
    percent = error / STOICH * 100

    if abs(error) <= 0.2:
        status = ("ok")
    elif error > 0:
        status = ("rich")
    else:
        status = ("lean")

    return error,percent,status