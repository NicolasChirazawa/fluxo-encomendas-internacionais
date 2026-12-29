def search_value_dict_valid (dict_full, array_keys):
    if dict_full == None:
        return None
    
    dict_value = dict_full

    for key in array_keys:
        try:
            dict_value = dict_value[key]
        except:
            all_options_list   = dict_full.keys()
            level_options_list = dict_value.keys()

            all_options         = ", ".join(all_options_list)
            level_options_list  = ", ".join(dict_value.keys())

            print(
                "There is no valid key [" + 
                key + 
                "] on the possible value(s) [" + 
                level_options_list + 
                "] in the full list [" +
                all_options +
                "]"
            )

            return None

    return dict_value

def search_value_dict_conflict (dict_full, array_keys):
    dict_value = dict_full

    for key in array_keys:
        try:
            dict_value = dict_value[key]

        except:
            all_options_list   = dict_full.keys()
            level_options_list = dict_value.keys()

            all_options         = ", ".join(all_options_list)
            level_options_list  = ", ".join(dict_value.keys())

            raise ValueError(
                "There is no valid key [" + 
                key + 
                "] on the possible value(s) [" + 
                level_options_list + 
                "] in the full list [" +
                all_options +
                "]"
            )

    return dict_value