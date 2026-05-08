def count_log_levels(df):

    return df['Level'].value_counts()

def get_errors(df):

    return df[df['Level'] == 'ERROR']