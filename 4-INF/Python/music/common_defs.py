
### CONSTANTS ###

MIN_ASCII_CHAR = 32                 # minimum ASCII printable character
MAX_ASCII_CHAR = 126                # maximum ASCII printable character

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
