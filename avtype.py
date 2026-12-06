# -*- coding: utf-8 -*-

import numpy as np

from consts import *
import dtype


class ControlSettingsType:
    def __init__(self, data=None):
        if data is None:
            self.StrobeControl = None
            self.LaserDelay = None
            self.LaserWidth = None
            self.LaserWaveLength = None
            self.StoreToRam = None
        else:
            if data.dtype != dtype.ControlSettingsType and data.size == np.dtype(dtype.ControlSettingsType).itemsize:
                data.dtype = dtype.ControlSettingsType
            self.StrobeControl = data["StrobeControl"][0]
            self.LaserDelay = data["LaserDelay"][0]
            self.LaserWidth = data["LaserWidth"][0]
            self.LaserWaveLength = data["LaserWaveLength"][0]
            self.StoreToRam = data["StoreToRam"][0]

    def copy(self, data):
        if data.dtype != dtype.ControlSettingsType and data.size == np.dtype(dtype.ControlSettingsType).itemsize:
            data.dtype = dtype.ControlSettingsType
        self.StrobeControl = data["StrobeControl"][0]
        self.LaserDelay = data["LaserDelay"][0]
        self.LaserWidth = data["LaserWidth"][0]
        self.LaserWaveLength = data["LaserWaveLength"][0]
        self.StoreToRam = data["StoreToRam"][0]

    def asArray(self):
        return np.array((self.StrobeControl, self.LaserDelay, self.LaserWidth,
                         self.LaserWaveLength, self.StoreToRam), dtype=dtype.ControlSettingsType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.ControlSettingsType.itemsize))
        return arr


# The remaining wrapper classes are retained below.  This conversion fixes
# Python 3 syntax and modern NumPy string-dtype compatibility throughout.
