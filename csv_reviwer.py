# This is the programm that makes a review of given csv file
import pandas as pd
class Reader:
    def __init__(self, path):
        self.csv_file_path = path
        self.DataFrame = None
        self.length = 0
    def read(self):
        df = pd.read_csv(self.csv_file_path)
        self.DataFrame = df
        return f" You have a dataset with {len(df)} records"
    def __len__(self):
        return self.length
    
class BasicInfo:
    def __init__(self, df:pd.DataFrame):
        self._df = df

    def get_columns(self):
        return self._df.columns

    def get_shape(self):
        return self._df.shape

    def get_dtypes(self):
        return self._df.dtypes
    def get_sample_data(self, n):
        return self._df.sample(n)
    
class PartOfDataFrame:
    def __init__(self, df:pd.DataFrame):
        self.df = df
    def get_columns(self, *cols):
        if cols:
            columns_list = list(cols)
            return self.df.loc[:, columns_list]
        return f"something is wrong"
    def get_rows(self, limit1:int, limit2:int):
        if not limit1:
            limit1 = 0
        if not limit2:
            limit2 = Reader.ř_len__()-1
        return self.df.loc[limit1:limit2]
    def get_specific_subtable(self, *cols, row1:int, row2:int):
        col_list = list(cols)
        if not row1:
            row1 = 0
        if not row2:
            row2 = Reader.__len__()-1
        return self.df.loc[row1:row2, col_list]
    
class SpecificQueries:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def sort_by_column(self, col:str, asc:bool):
        return self.df.sort_values([col], ascending=asc)
    
    def rename_column(self, old_col_name:str, new_col_name:str):
        self.df.rename(columns={old_col_name: new_col_name}, inplace=True)

    def drop_column(self, col:str):
        self.df.drop(columns=[col], axis=1,inplace=True)
    
    def group_data(self, col1, col2):
        return self.df.groupby(col1)[col2]
    
class CombineDF:
    def __init__(self, df:pd.DataFrame):
        self.df=df
    def concatenate_dfs(self, new_df:pd.DataFrame):
        combined_df = pd.concat([self.df, new_df])
        return combined_df
    def join_dfs(self, new_df, column_to_merge, type_of_joining, left_or_right):
        if left_or_right == 'left':
            combined_df = pd.merge(self.df, new_df, left_on=column_to_merge, how=type_of_joining)
        elif left_or_right == 'right':
            combined_df = pd.merge(self, new_df, right_on=column_to_merge, how=type_of_joining)
class HandleMissingValues():
    def __init__(self, df:pd.DataFrame):
        self.df = df
    def get_missing(self):
        return f'Your dataset has {self.df.isna().sum()} NAN values'
    def drop_missing(self):
        self.df.dropna()
    def fill_missing_dummy(self, value):
        self.df.fillna(value)
    def fill_missing_with_pattern(self):
        self.df.interpolate()
class AdvancedOperations:
    def __init__(self, df:pd.DataFrame):
        self.df = df 
    def create_pivot(self, column, index_col, values_col):
        pivot = self.df.pivot(columns=column, index=index_col, values=values_col)
        return pivot
    def shift_data(self, n, column:str):
        return self.df[column].shift(n)
    def rank_column(self, col:str):
        return self.df[col].rank(ascending=False)
    def cumuliative_sum(self, col:str):
        return self.df[col].cumsum()
    
class Service:
    def __init__(self):
        self.exit = False
        pass
    def __str__(self):
        return f"Hello, provide a path to yout .csv file please"
    def run(self):
        self.__str__()
        df_path = input()
        reader = Reader(df_path)
        reader.read()
        df = reader.DataFrame
        while not self.exit:
            
            choose_class = int(input("chosee classification: 1- Basic info \n 2-Part of the dataframe \n 3-Specific queries \n 4-Combine dfs \n 5-Missing values \n 6-Advanced operations. \n 7-exit "))
            if choose_class == 1:
                basicinfo = BasicInfo(df=df)
                choose_method = int(input('1-get columns, 2-get shape, 3-get dtypes, 4-get sample data'))
                if choose_method == 1:
                    print(basicinfo.get_columns())
                elif choose_method ==2:
                    print(basicinfo.get_shape())
                elif choose_method == 3:
                    print(basicinfo.get_dtypes())
                elif choose_method == 4:
                    n = int(input("how much rows u want in sample"))
                    print(basicinfo.get_sample_data(n))
                else:
                    continue
            
            elif choose_class == 2:
                part = PartOfDataFrame(df=df)
                choose_method = int(input('1-get columns, 2-get rows, 3-get specific subtable'))
                if choose_method == 1:
                    cols = input("paste ur cols")
                    print(part.get_columns(cols.split(' ')))
                elif choose_method ==2:
                    n1 = int(input('choose at what row to start'))
                    n2 = int(input('choose at what row to start'))
                    print(part.get_rows(n1, n2))
                elif choose_method == 3:
                    cols = input("paste ur cols")
                    n1 = int(input('choose at what row to start'))
                    n2 = int(input('choose at what row to start'))
                    print(part.get_specific_subtable(cols.split(' '), n1, n2))

            elif choose_class == 3:
                model = SpecificQueries(df=df)
                choose_method = int(input('1-sort_by_column, 2- rename column, 3-drop column, 4-group_data'))
                if choose_method == 1:
                    cols = input("paste ur cols")
                    order = input("*Optional:  do u want descending order(type True or False)")
                    print(model.sort_by_column(cols,order))
                elif choose_method ==2:
                    old_col = input("type column name that u wanna change")
                    new_col = input("type new name for it")
                    print(model.rename_column(old_col_name=old_col, new_col_name=new_col))
                elif choose_method == 3:
                    col = input("paste the column u want to drop")
                    print(model.drop_column(col))
                elif choose_method == 4:
                    col1 = input('1st column that will be grouped')
                    col2 = input('2nd column that will be grouped')
                    print(model.group_data(col1, col2))



            elif choose_class == 4:
                model = CombineDF(df=df)
                choose_method = int(input('1-concat dataframes, 2-join dataframes'))
                if choose_method == 1:
                    path = input("paste file 4 second df u want to concat with origional one")
                    reader2 = Reader(path)
                    reader2.read()

                    new_df = reader2.DataFrame

                    print(model.concatenate_dfs(new_df))

                elif choose_method ==2:
                    path = input("paste file 4 second df u want to concat with origional one")
                    reader2 = Reader(path)
                    reader2.read()
                    new_df = reader2.DataFrame
                    colname = input('column that will be used to concat')
                    typa_join = input('type of joining u want')
                    l_or_r_join = input('left or right?')
                    print(model.join_dfs(new_df=new_df, column_to_merge=colname, left_or_right=l_or_r_join, type_of_joining=typa_join))

            
            elif choose_class == 5:
                model = HandleMissingValues(df=df)
                choose_method = int(input('1 - get missing count, 2 - drop rows with missing values, 3 - fill missing with dummy value, 4 - fill missing with pattern (interpolation)\n'))
                if choose_method == 1:
                    print(model.get_missing())
                elif choose_method == 2:
                    df = model.drop_missing()
                    print("Missing values dropped successfully.")
                elif choose_method == 3:
                    val = int(input("Enter dummy value to fill missing spots: "))
                    df = model.fill_missing_dummy(val)
                    print("Missing values filled with dummy value.")
                elif choose_method == 4:
                    df = model.fill_missing_with_pattern()
                    print("Missing values interpolated successfully.")


            elif choose_class == 6:
                model = AdvancedOperations(df=df)
                choose_method = int(input('1 - create pivot table, 2 - shift data, 3 - rank column, 4 - cumulative sum\n'))
                if choose_method == 1:
                    idx = input("Enter index column: ")
                    col = input("Enter pivot columns: ")
                    vals = input("Enter values column: ")
                    print(model.create_pivot(column=col, index_col=idx, values_col=vals))
                elif choose_method == 2:
                    col = input("Enter column name to shift: ")
                    periods = int(input("Enter number of periods to shift (positive or negative integer): "))
                    print(model.shift_data(periods, col))
                elif choose_method == 3:
                    col = input("Enter column name to rank: ")
                    print(model.rank_column(col))
                elif choose_method == 4:
                    col = input("Enter column name for cumulative sum: ")
                    print(model.cumulative_sum(col))
            elif choose_class==7:
                return f"programm is finished"

if __name__ == "__main__":
    service = Service()
    service.run()