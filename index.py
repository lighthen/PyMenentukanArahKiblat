import math

def arah_kiblat(lat, lon):
    # INPUT
    # 1. Tetapkan koordinat Ka'bah
    lat_k = 21.4225   # latitude Ka'bah (derajat)
    lon_k = 39.8262   # longitude Ka'bah (derajat)

    # 2. Konversi derajat ke radian rumus trigono
    lat = math.radians(lat)
    lon = math.radians(lon)
    lat_k = math.radians(lat_k)
    lon_k = math.radians(lon_k)

    
    # 3. Hitung selisih bujur (Δlongitude)
    # Menentukan pergeseran timur–barat
    delta_lon = lon_k - lon

    # 4. Hitung komponen arah kiblat
    # x : komponen timur–barat
    # y : komponen utara–selatan
    x = math.sin(delta_lon)
    y = math.cos(lat) * math.tan(lat_k) - math.sin(lat) * math.cos(delta_lon)

    # 5. Hitung sudut arah (theta)
    theta = math.atan2(x, y)

    # 6. Konversi radian ke derajat
    azimuth = math.degrees(theta)

    # 7. Normalisasi sudut
    azimuth = (azimuth + 360) % 360

    # OUTPUT
    return azimuth

# Lokasi: Cirebon
print("Arah kiblat:", arah_kiblat(-6.7320, 108.5523), "derajat dari utara")
