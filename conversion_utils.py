def convert_linear(value, scale, input_offset=0, output_offset=0):
    return (value + input_offset) * scale + output_offset
