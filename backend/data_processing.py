import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer


class RockfallDataProcessor:
    """
    Compatibility class for loading pickled ML artifacts that reference
    the top-level `data_processing` module.
    """

    def __init__(self, file_path=None, test_size=0.2, random_state=42):
        self.file_path = file_path
        self.test_size = test_size
        self.random_state = random_state
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.imputer = SimpleImputer(strategy='median')
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.feature_names = None

    def load_data(self, file_path=None):
        if file_path is None:
            file_path = self.file_path

        if file_path is None:
            raise ValueError(
                "No file path provided. Please provide a file path when initializing "
                "the class or when calling load_data()."
            )

        data = pd.read_csv(file_path)
        return data

    def preprocess_data(self, data, target_column='Risk_Level', fit=False, y=None):
        df = data.copy()

        numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
        categorical_cols = df.select_dtypes(include=['object', 'category']).columns

        if fit:
            df[numeric_cols] = self.imputer.fit_transform(df[numeric_cols])
        else:
            df[numeric_cols] = self.imputer.transform(df[numeric_cols])

        for col in categorical_cols:
            if df[col].isnull().any():
                mode_val = df[col].mode()[0]
                df[col] = df[col].fillna(mode_val)

        if fit:
            self.categories_ = {}
            for col in categorical_cols:
                if col != target_column:
                    self.categories_[col] = df[col].astype(str).unique()

        for col in categorical_cols:
            if col != target_column and col in df.columns:
                if fit:
                    if not hasattr(self, 'label_encoders_'):
                        self.label_encoders_ = {}
                    self.label_encoders_[col] = LabelEncoder()
                    df[col] = self.label_encoders_[col].fit_transform(df[col].astype(str))
                else:
                    if hasattr(self, 'label_encoders_') and col in self.label_encoders_:
                        known_labels = set(self.label_encoders_[col].classes_)
                        mask = ~df[col].astype(str).isin(known_labels)
                        if mask.any():
                            temp_col = df[col].copy()
                            temp_col[mask] = next(iter(known_labels))
                            df[col] = self.label_encoders_[col].transform(temp_col.astype(str))
                            df.loc[mask, col] = -1
                        else:
                            df[col] = self.label_encoders_[col].transform(df[col].astype(str))

        if fit:
            self.feature_names = [col for col in df.columns if col != target_column]

        if y is not None and hasattr(y, 'dtype') and str(y.dtype) == 'object':
            if fit:
                self.target_encoder_ = LabelEncoder()
                y_transformed = self.target_encoder_.fit_transform(y.astype(str))
            else:
                if hasattr(self, 'target_encoder_'):
                    known_targets = set(self.target_encoder_.classes_)
                    y_series = y.astype(str)
                    mask = ~y_series.isin(known_targets)
                    if mask.any():
                        y_temp = y_series.copy()
                        y_temp[mask] = self.target_encoder_.classes_[0]
                        y_transformed = self.target_encoder_.transform(y_temp)
                        y_transformed[mask] = -1
                    else:
                        y_transformed = self.target_encoder_.transform(y_series)
                else:
                    raise ValueError("Target encoder not fitted. Call with fit=True first.")
            return df.values, y_transformed

        if target_column in df.columns and str(df[target_column].dtype) == 'object':
            if fit:
                self.target_encoder_ = LabelEncoder()
                y_transformed = self.target_encoder_.fit_transform(df[target_column].astype(str))
            else:
                if hasattr(self, 'target_encoder_'):
                    known_targets = set(self.target_encoder_.classes_)
                    y_series = df[target_column].astype(str)
                    mask = ~y_series.isin(known_targets)
                    if mask.any():
                        y_temp = y_series.copy()
                        y_temp[mask] = self.target_encoder_.classes_[0]
                        y_transformed = self.target_encoder_.transform(y_temp)
                        y_transformed[mask] = -1
                    else:
                        y_transformed = self.target_encoder_.transform(y_series)
                else:
                    raise ValueError("Target encoder not fitted. Call with fit=True first.")
            return df.drop(columns=[target_column], errors='ignore').values, y_transformed

        if target_column in df.columns:
            return df.drop(columns=[target_column], errors='ignore').values, df[target_column].values

        return df.values

    def split_data(self, X, y):
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=self.test_size, random_state=self.random_state, stratify=y
        )

        self.X_train, self.X_test = X_train, X_test
        self.y_train, self.y_test = y_train, y_test

        return X_train, X_test, y_train, y_test

    def scale_features(self, X_train, X_test):
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        return X_train_scaled, X_test_scaled

    def process(self, file_path=None, target_column='Risk_Level'):
        data = self.load_data(file_path)
        X, y = self.preprocess_data(data, target_column)
        X_train, X_test, y_train, y_test = self.split_data(X, y)
        X_train_scaled, X_test_scaled = self.scale_features(X_train, X_test)
        return X_train_scaled, X_test_scaled, y_train, y_test

    def get_feature_importance(self, model, top_n=10):
        if hasattr(model, 'feature_importances_'):
            importances = model.feature_importances_
        elif hasattr(model, 'coef_'):
            importances = model.coef_[0] if len(model.coef_.shape) > 1 else model.coef_
        else:
            raise ValueError("Model does not have feature_importances_ or coef_ attribute.")

        feature_importance = pd.DataFrame({
            'feature': self.feature_names,
            'importance': importances
        })

        feature_importance['abs_importance'] = np.abs(feature_importance['importance'])
        feature_importance = feature_importance.sort_values('abs_importance', ascending=False)

        return feature_importance.head(top_n)
