import converters

print('Three meters is', converters.m_to_cm(3), 'cm')
print('100 cm is', round(converters.cm_to_inch(100), 2), 'inches')
print('5 feet 10 inches is', converters.feet_inch_to_cm(5, 10), 'cm')
