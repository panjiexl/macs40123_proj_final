import pandas as pd
def stub_audio_features(df, col): return pd.DataFrame({"music_valence_stub":[0.0]*len(df),"music_energy_stub":[0.0]*len(df)})
def stub_image_features(df, col): return pd.DataFrame({"img_emotion_valence_stub":[0.0]*len(df),"img_face_prob_stub":[0.0]*len(df)})
