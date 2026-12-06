
### LIBRARIES ###

import curses as cur
import sys as sys
import tabulate as tab

import common_defs as cdf



### CONSTANTS ###

scale_grades_list = \
{
  '1^':     0,
  '3+^':    4,
  '3-^':    3,
  '5^':     7,
  '2^':     2,
  '4^':     5,
  '6^':     9,
  '9^':     14,
  '7-^':    10,
  '7+^':    11,
}

chord_variations_list = \
{
  '':       ['1^', '3+^', '5^'],              # major
  'm':      ['1^', '3-^', '5^'],              # minor
  'sus2':   ['1^', '2^', '5^'],               # suspended 2nd
  'sus4':   ['1^', '4^', '5^'],               # suspended 4th
  '5':      ['1^', '5^'],                     # 5th without 3rd (power-chord)
  'add6':   ['1^', '3+^', '5^', '6^'],        # major with 6th
  'add9':   ['1^', '3+^', '5^', '9^'],        # major with 9th
  '7':      ['1^', '3+^', '5^', '7-^'],       # major with 7th minor
  'maj7':   ['1^', '3+^', '5^', '7+^'],       # major with 7th major
  'm7':     ['1^', '3-^', '5^', '7-^'],       # minor with 7th minor
}



### FUNCTIONS ###

def throw_exception( error_message ) :
  ''' Function to raise exceptions and highlight error message. '''
  # define terminal colors for error and reset modes
  err_color = cdf.ansi_style_table['yellow']
  rst_color = cdf.ansi_style_table['end']
  # concatenate error message and throw exception
  err_msg = err_color + error_message + rst_color
  # trigger error
  raise Exception(err_msg)

def fetch_argument( input_args ) :
  args_offset = 1
  if len(input_args) != 1 + args_offset :
    err_msg = 'Invalid number of inputs arguments: 1 expected'
    throw_exception(err_msg)
  return input_args[args_offset]

def preliminary_checks( chord_id ) :
  # check chord base
  chord_base = ''
  for note_id in cdf.full_scale_notes_list :
    if chord_id.startswith(note_id) :
      chord_base = note_id
      break
  if not(chord_base) :
    err_msg = 'Invalid chord base: ' + str(chord_id)
    throw_exception(err_msg)
  # check chord variant
  chord_var = chord_id[len(chord_base):]
  if not(chord_var in chord_variations_list.keys()) :
    err_msg = 'Invalid chord variant: ' + str(chord_var)
    throw_exception(err_msg)
  return chord_base, chord_var

def get_note_from_offset( base_note, ofst_idx ) :
  notes_num = len(cdf.full_scale_notes_list)
  base_idx = cdf.full_scale_notes_list.index(base_note)
  ofst_note = cdf.full_scale_notes_list[(base_idx + ofst_idx) % notes_num]
  return ofst_note

def get_notes_from_chord( chord_base, chord_var ) :
  grades_dict = {}
  for note_grade in chord_variations_list[chord_var] :
    note_id = get_note_from_offset(chord_base, scale_grades_list[note_grade])
    grades_dict[note_grade] = note_id
  return grades_dict

def format_grades( chord_id, grades_dict ) :
  grades_list = []
  for grade_key in grades_dict.keys() :
    grades_list.append([grade_key, grades_dict[grade_key]])
  grades_string = tab.tabulate(grades_list, headers=[chord_id, 'chord'], tablefmt="grid", numalign="center", stralign="left", maxcolwidths=None)
  return grades_string

def print_list( window, strings_list ) :
  for entry_dict in strings_list :
    window.addstr(entry_dict['chars'], entry_dict['style'])

def chord_exploder_main( window, color_pairs ) :
  # define constants
  strings_list = []
  header_struct = {'chars': ' CHORD EXPLODER \n\n', 'style': color_pairs['entry_idle'] | cur.A_REVERSE}
  input_struct = {'chars': ' Enter chord ID: ', 'style': color_pairs['entry_idle']}
  string_min_length = len(input_struct['chars'])
  # initialize operation
  strings_list.append(header_struct)
  strings_list.append(input_struct)
  run_flag = True
  # enter loop to display user entry
  while run_flag == True :
    window.clear()
    print_list(window, strings_list)
    input_char = -1
    while input_char == -1 :
      input_char = window.getch()
    if (input_char == cur.KEY_BACKSPACE) or (chr(input_char) == '\b') :
      # handle special BACKSPACE key
      if len(strings_list[-1]['chars']) > string_min_length :
        strings_list[-1]['chars'] = strings_list[-1]['chars'][: -1]
    elif (input_char == cur.KEY_ENTER) or (chr(input_char) == '\n') :
      # handle special ENTER key
      chord_id = strings_list[-1]['chars'][string_min_length :]
      chord_base, chord_var = preliminary_checks(chord_id)
      grades_dict = get_notes_from_chord(chord_base, chord_var)
      output_list = []
      output_list.append(header_struct)
      output_list.append({'chars': format_grades(chord_id, grades_dict), 'style': color_pairs['entry_idle']})
      output_list.append({'chars': '\n\n[Press ENTER to continue or ESC to exit]', 'style': color_pairs['entry_idle']})
      window.clear()
      print_list(window, output_list)
      while True :
        input_char = -1
        while input_char == -1 :
          input_char = window.getch()
        if (input_char == cur.KEY_ENTER) or (chr(input_char) == '\n') :
          # handle special ENTER key
          strings_list[-1]['chars'] = strings_list[-1]['chars'][: string_min_length]
          break
        elif (input_char == cur.KEY_EXIT) or (chr(input_char) == '\x1b') :
          # handle special ESC key
          run_flag = False
          break
    elif (input_char >= cdf.MIN_ASCII_CHAR) and (input_char <= cdf.MAX_ASCII_CHAR) :
      # handle standard printable key
      strings_list[-1]['chars'] += chr(input_char)
