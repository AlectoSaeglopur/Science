
### CONSTANTS ###

MIN_ASCII_CHAR = 32                     # minimum ASCII printable character
MAX_ASCII_CHAR = 126                    # maximum ASCII printable character
debug_log_file = '.\\debug.log'         # file for debug prints

ansi_style_table = \
{
  'yellow':         '\033[1;93m',
  'blue':           '\033[1;94m',
  'italic':         '\033[3m',
  'underline':      '\033[4m',
  'end':            '\033[0m',
}

full_scale_notes_list = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
full_scale_notes_num = len(full_scale_notes_list)



### FUNCTIONS ###

def throw_exception( error_message ) :
  ''' Function to raise exceptions and highlight error message. '''
  # define terminal colors for error and reset modes
  err_color = ansi_style_table['yellow']
  rst_color = ansi_style_table['end']
  # concatenate error message and throw exception
  err_msg = err_color + error_message + rst_color
  # trigger error
  raise Exception(err_msg)

def debug_print_log( msg_string ) :
  ''' Function to print into .log file strings for debug purpose '''
  with open(debug_log_file, 'w', encoding = 'utf-8') as fid :
    fid.write(msg_string)

def format_tabulate_header( table_text, header ) :
  header_str_len = 1
  header_end_len = 2
  table_lines = table_text.splitlines(keepends=True)
  row_len = len(table_lines[0])
  table_text = ''
  for line_idx, line_text in enumerate(table_lines) :
    if line_idx == 0 :
      line_text = '+' + (row_len - header_str_len - header_end_len) * '=' + '+\n'
      header_delimiter_string = line_text
    elif line_idx == 1 :
      num_spaces_tot = row_len - header_str_len - header_end_len - len(header)
      num_spaces_str = num_spaces_tot // 2
      num_spaces_end = num_spaces_tot - num_spaces_str
      line_text = '\u2551' + num_spaces_str * ' ' + header + num_spaces_end * ' ' + '\u2551\n'
    elif line_idx == 2 :
      line_text = header_delimiter_string
    table_text += line_text
  return table_text
