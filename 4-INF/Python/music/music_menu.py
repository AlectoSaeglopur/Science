
### LIBRARIES ###

import curses as cur                                    # requires "pip install windows-curses"
import os.path as osp
import shutil as sht

import common_defs as cdf
import chord_exploder as cex



### CONSTANTS ###

color_dict = \
{
  'entry_idle' :
  {
    'fg':   cur.COLOR_CYAN,
    'bg':   cur.COLOR_BLACK,
  },
  'entry_selected' :
  {
    'fg':   cur.COLOR_WHITE,
    'bg':   cur.COLOR_BLUE,
  },
}

menu_tree = \
{
  'MUSIC ASSISTANT':
  {
    'GUITAR':
    {
      'GUITAR TUNER': 'guitar_tuner.py',
    },
    'PIANO':
    {
    },
    'THEORY':
    {
      'CHORD EXPLORER': 'cex.chord_exploder_main',
      'CHORD SHIFTER': None,
    }
  }
}



### FUNCTIONS ###

def initialize_colors( ) :
  cur.start_color()
  color_pairs = {}
  for color_idx, color_key in enumerate(color_dict.keys()) :
    cur.init_pair(color_idx + 1, color_dict[color_key]['fg'], color_dict[color_key]['bg'])
    color_pairs[color_key] = cur.color_pair(color_idx + 1)
  return color_pairs

def break_execution( ) :
  pychace_path = '.\\__pycache__'
  # move terminal back to original status, clear temporary folders and exit
  cur.endwin()
  if osp.exists(pychace_path) :
    sht.rmtree(pychace_path)
  exit()

def add_menu_title( ) :
  menu_branch = menu_tree
  for idx in entry_idx_sequence[:-1] :
    menu_branch = menu_branch[list(menu_branch.keys())[idx]]
  title_string = list(menu_branch.keys())[entry_idx_sequence[-1]]
  window.addstr(' ' + title_string + ' \n\n', color_pairs['entry_idle'] | cur.A_REVERSE)

def get_menu_entries( ) :
  menu_branch = menu_tree
  for idx in entry_idx_sequence :
    menu_branch = menu_branch[list(menu_branch.keys())[idx]]
  entries_list = list(menu_branch.keys())
  # add automatically the EXIT or BACK final entry
  if len(entry_idx_sequence) == 1 :
    entries_list.append('EXIT')
  else :
    entries_list.append('BACK')
  entries_number = len(entries_list)
  return entries_list, entries_number

def get_branch_child( ) :
  menu_branch = menu_tree
  for idx in entry_idx_sequence :
    menu_branch = menu_branch[list(menu_branch.keys())[idx]]
  return menu_branch

def display_menu( window ) :
  head_entry_idx = 0
  # enter endless loop
  while True :
    # clear screen
    window.clear()
    # add menu title
    add_menu_title()
    entries_list, entries_number = get_menu_entries()
    for i in range(entries_number) :
      # add idle-colored option index
      window.addstr(str(i + 1) +'. ', color_pairs['entry_idle'])
      # add menu option
      window.addstr(entries_list[i] + '\n', color_pairs['entry_selected'] if i == head_entry_idx else color_pairs['entry_idle'])
    try :
      input_char = -1
      while input_char == -1 :
        # check if input character has been provided by user
        input_char = window.getch()
      # parse UP key action
      if input_char == cur.KEY_UP :
        # change selected line to previous
        head_entry_idx = (head_entry_idx - 1 + entries_number) % entries_number
      # parse DOWN key action
      elif input_char == cur.KEY_DOWN:
        # change selected line to next
        head_entry_idx = (head_entry_idx + 1) % entries_number
      # parse ENTER key action (NB: ENTER key = "\n" if cur.nonl() is called)
      elif (input_char == cur.KEY_ENTER) or (chr(input_char) in '\n') :
        # check if EXIT action is requested
        if entries_list[head_entry_idx] == 'EXIT' :
          break_execution()
        elif entries_list[head_entry_idx] == 'BACK' :
          entry_idx_sequence.pop()
          head_entry_idx = 0
        else :
          entry_idx_sequence.append(head_entry_idx)
          head_entry_idx = 0
          branch_child = get_branch_child()
          if isinstance(branch_child, dict) :
            pass
          elif isinstance(branch_child, str) :
            eval(branch_child + '(window, color_pairs)')
            entry_idx_sequence.pop()
          else :
            err_msg = 'Invalid tree node: ' + str(branch_child)
            cdf.throw_exception(err_msg)




      else:
        window.addstr('\nThe pressed key "{}" ({}) is not associated to any menu function\n'.format(chr(input_char), input_char))
        window.nodelay(False)
        window.getch()
        window.nodelay(True)
    except KeyboardInterrupt :
      # stop execution upon Ctrl+C shortcut
      break_execution()



### PROCESSING ###

if __name__ == '__main__':
  window = cur.initscr()                             # initialize the library and return a WindowObject representing the whole screen
  window.keypad(True)                                   # allow escape sequences generated via keyboard to be interpreted by curses
  cur.cbreak()                                       # keys are read one by one (no need to wait for Enter or new line)
  cur.noecho()                                       # echoing of input characters is turned off
  window.nodelay(True)                                  # makes input reads non-blocking, i.e. script does not pause waiting for a key press (when no input is ready -1 is returned)
  color_pairs = initialize_colors()
  cur.curs_set(False)                                # hide cursor during execution
  entry_idx_sequence = [0]
  display_menu(window)



### NOTES ###

# 1. References for Python's curses:
#   - https://docs.python.org/2/library/curses.html
#   - https://docs.python.org/3/howto/curses.html
