# -*- coding: utf-8 -*-
import numpy as np
from consts import *
import dtype


def _prepare_array(data, data_dtype):
    """Return an array view using the requested structured dtype."""
    if data.dtype != data_dtype:
        data = np.asarray(data, dtype=data_dtype)
    elif data.size == data_dtype.itemsize:
        data.dtype = data_dtype
    return data


def _field(data, name):
    return data[name][0]


class ControlSettingsType:
    def __init__(self, data=None):
        if data is None:
            self.StrobeControl = None
            self.LaserDelay = None
            self.LaserWidth = None
            self.LaserWaveLength = None
            self.StoreToRam = None
        else:
            data = _prepare_array(data, dtype.ControlSettingsType)
            self.StrobeControl = _field(data, "StrobeControl")
            self.LaserDelay = _field(data, "LaserDelay")
            self.LaserWidth = _field(data, "LaserWidth")
            self.LaserWaveLength = _field(data, "LaserWaveLength")
            self.StoreToRam = _field(data, "StoreToRam")

    def copy(self, data):
        data = _prepare_array(data, dtype.ControlSettingsType)
        self.StrobeControl = _field(data, "StrobeControl")
        self.LaserDelay = _field(data, "LaserDelay")
        self.LaserWidth = _field(data, "LaserWidth")
        self.LaserWaveLength = _field(data, "LaserWaveLength")
        self.StoreToRam = _field(data, "StoreToRam")

    def asArray(self):
        return np.array((self.StrobeControl, self.LaserDelay, self.LaserWidth,
                         self.LaserWaveLength, self.StoreToRam),
                        dtype=dtype.ControlSettingsType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.ControlSettingsType.itemsize))
        return arr


class DarkCorrectionType:
    def __init__(self, data=None):
        if data is None:
            self.Enable = None
            self.ForgetPercentage = None
        else:
            data = _prepare_array(data, dtype.DarkCorrectionType)
            self.Enable = _field(data, "Enable")
            self.ForgetPercentage = _field(data, "ForgetPercentage")

    def copy(self, data):
        data = _prepare_array(data, dtype.DarkCorrectionType)
        self.Enable = _field(data, "Enable")
        self.ForgetPercentage = _field(data, "ForgetPercentage")

    def asArray(self):
        return np.array((self.Enable, self.ForgetPercentage), dtype=dtype.DarkCorrectionType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.DarkCorrectionType.itemsize))
        return arr


class DetectorType:
    def __init__(self, data=None):
        names = ("SensorType", "NrPixels", "aFit", "NLEnable", "aNLCorrect",
                 "aLowNLCounts", "aHighNLCounts", "Gain", "Reserved", "Offset",
                 "ExtOffset", "DefectivePixels")
        if data is None:
            for name in names:
                setattr(self, name, None)
        else:
            data = _prepare_array(data, dtype.DetectorType)
            for name in names:
                value = data[name]
                setattr(self, name, value[0])

    def copy(self, data):
        data = _prepare_array(data, dtype.DetectorType)
        for name in ("SensorType", "NrPixels", "aFit", "NLEnable", "aNLCorrect",
                     "aLowNLCounts", "aHighNLCounts", "Gain", "Reserved", "Offset",
                     "ExtOffset", "DefectivePixels"):
            setattr(self, name, data[name][0])

    def asArray(self):
        return np.array((self.SensorType, self.NrPixels, self.aFit, self.NLEnable,
                         self.aNLCorrect, self.aLowNLCounts, self.aHighNLCounts,
                         self.Gain, self.Reserved, self.Offset, self.ExtOffset,
                         self.DefectivePixels), dtype=dtype.DetectorType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.DetectorType.itemsize))
        return arr


class SmoothingType:
    def __init__(self, data=None):
        if data is None:
            self.SmoothPix = None
            self.SmoothModel = None
        else:
            data = _prepare_array(data, dtype.SmoothingType)
            self.SmoothPix = _field(data, "SmoothPix")
            self.SmoothModel = _field(data, "SmoothModel")

    def copy(self, data):
        data = _prepare_array(data, dtype.SmoothingType)
        self.SmoothPix = _field(data, "SmoothPix")
        self.SmoothModel = _field(data, "SmoothModel")

    def asArray(self):
        return np.array((self.SmoothPix, self.SmoothModel), dtype=dtype.SmoothingType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.SmoothingType.itemsize))
        return arr


class SpectrumCalibrationType:
    def __init__(self, data=None):
        if data is None:
            self.Smoothing = SmoothingType()
            self.CalInttime = None
            self.aCalibConvers = None
        else:
            data = _prepare_array(data, dtype.SpectrumCalibrationType)
            self.Smoothing = SmoothingType(data["Smoothing"])
            self.CalInttime = _field(data, "CalInttime")
            self.aCalibConvers = _field(data, "aCalibConvers")

    def copy(self, data):
        data = _prepare_array(data, dtype.SpectrumCalibrationType)
        self.Smoothing = SmoothingType(data["Smoothing"])
        self.CalInttime = _field(data, "CalInttime")
        self.aCalibConvers = _field(data, "aCalibConvers")

    def asArray(self):
        return np.array((self.Smoothing.asArray(), self.CalInttime, self.aCalibConvers),
                        dtype=dtype.SpectrumCalibrationType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.SpectrumCalibrationType.itemsize))
        return arr


class IrradianceType:
    def __init__(self, data=None):
        if data is None:
            self.IntensityCalib = SpectrumCalibrationType()
            self.CalibrationType = None
            self.FiberDiameter = None
        else:
            data = _prepare_array(data, dtype.IrradianceType)
            self.IntensityCalib = SpectrumCalibrationType(data["IntensityCalib"])
            self.CalibrationType = _field(data, "CalibrationType")
            self.FiberDiameter = _field(data, "FiberDiameter")

    def copy(self, data):
        data = _prepare_array(data, dtype.IrradianceType)
        self.IntensityCalib = SpectrumCalibrationType(data["IntensityCalib"])
        self.CalibrationType = _field(data, "CalibrationType")
        self.FiberDiameter = _field(data, "FiberDiameter")

    def asArray(self):
        return np.array((self.IntensityCalib.asArray(), self.CalibrationType,
                         self.FiberDiameter), dtype=dtype.IrradianceType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.IrradianceType.itemsize))
        return arr


class TriggerType:
    def __init__(self, data=None):
        if data is None:
            self.Mode = None
            self.Source = None
            self.SourceType = None
        else:
            data = _prepare_array(data, dtype.TriggerType)
            self.Mode = _field(data, "Mode")
            self.Source = _field(data, "Source")
            self.SourceType = _field(data, "SourceType")

    def copy(self, data):
        data = _prepare_array(data, dtype.TriggerType)
        self.Mode = _field(data, "Mode")
        self.Source = _field(data, "Source")
        self.SourceType = _field(data, "SourceType")

    def asArray(self):
        return np.array((self.Mode, self.Source, self.SourceType), dtype=dtype.TriggerType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.TriggerType.itemsize))
        return arr


class MeasConfigType:
    def __init__(self, data=None):
        if data is None:
            self.StartPixel = None
            self.StopPixel = None
            self.IntegrationTime = None
            self.IntegrationDelay = None
            self.NrAverages = None
            self.CorDynDark = DarkCorrectionType()
            self.Smoothing = SmoothingType()
            self.SaturationDetection = None
            self.Trigger = TriggerType()
            self.Control = ControlSettingsType()
        else:
            data = _prepare_array(data, dtype.MeasConfigType)
            self.StartPixel = _field(data, "StartPixel")
            self.StopPixel = _field(data, "StopPixel")
            self.IntegrationTime = _field(data, "IntegrationTime")
            self.IntegrationDelay = _field(data, "IntegrationDelay")
            self.NrAverages = _field(data, "NrAverages")
            self.CorDynDark = DarkCorrectionType(data["CorDynDark"])
            self.Smoothing = SmoothingType(data["Smoothing"])
            self.SaturationDetection = _field(data, "SaturationDetection")
            self.Trigger = TriggerType(data["Trigger"])
            self.Control = ControlSettingsType(data["Control"])

    def copy(self, data):
        data = _prepare_array(data, dtype.MeasConfigType)
        self.StartPixel = _field(data, "StartPixel")
        self.StopPixel = _field(data, "StopPixel")
        self.IntegrationTime = _field(data, "IntegrationTime")
        self.IntegrationDelay = _field(data, "IntegrationDelay")
        self.NrAverages = _field(data, "NrAverages")
        self.CorDynDark = DarkCorrectionType(data["CorDynDark"])
        self.Smoothing = SmoothingType(data["Smoothing"])
        self.SaturationDetection = _field(data, "SaturationDetection")
        self.Trigger = TriggerType(data["Trigger"])
        self.Control = ControlSettingsType(data["Control"])

    def asArray(self):
        return np.array((self.StartPixel, self.StopPixel, self.IntegrationTime,
                         self.IntegrationDelay, self.NrAverages,
                         self.CorDynDark.asArray(), self.Smoothing.asArray(),
                         self.SaturationDetection, self.Trigger.asArray(),
                         self.Control.asArray()), dtype=dtype.MeasConfigType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.MeasConfigType.itemsize))
        return arr


class SendMeasConfigType:
    def __init__(self, data=None):
        if data is None:
            self.prefix = None
            self.Meas = MeasConfigType()
        else:
            data = _prepare_array(data, dtype.SendMeasConfigType)
            self.prefix = _field(data, "prefix")
            self.Meas = MeasConfigType(data["Meas"])

    def copy(self, data):
        data = _prepare_array(data, dtype.SendMeasConfigType)
        self.prefix = _field(data, "prefix")
        self.Meas = MeasConfigType(data["Meas"])

    def asArray(self):
        return np.array((self.prefix, self.Meas.asArray()), dtype=dtype.SendMeasConfigType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.SendMeasConfigType.itemsize))
        return arr


class TimeStampType:
    def __init__(self, data=None):
        if data is None:
            self.Date = None
            self.Time = None
        else:
            data = _prepare_array(data, dtype.TimeStampType)
            self.Date = _field(data, "Date")
            self.Time = _field(data, "Time")

    def copy(self, data):
        data = _prepare_array(data, dtype.TimeStampType)
        self.Date = _field(data, "Date")
        self.Time = _field(data, "Time")

    def asArray(self):
        return np.array((self.Date, self.Time), dtype=dtype.TimeStampType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.TimeStampType.itemsize))
        return arr


class SDCardType:
    def __init__(self, data=None):
        if data is None:
            self.Enable = None
            self.SpectrumType = None
            self.aFileRootName = None
            self.TimeStamp = TimeStampType()
        else:
            data = _prepare_array(data, dtype.SDCardType)
            self.Enable = _field(data, "Enable")
            self.SpectrumType = _field(data, "SpectrumType")
            self.aFileRootName = _field(data, "aFileRootName")
            self.TimeStamp = TimeStampType(data["TimeStamp"])

    def copy(self, data):
        data = _prepare_array(data, dtype.SDCardType)
        self.Enable = _field(data, "Enable")
        self.SpectrumType = _field(data, "SpectrumType")
        self.aFileRootName = _field(data, "aFileRootName")
        self.TimeStamp = TimeStampType(data["TimeStamp"])

    def asArray(self):
        return np.array((self.Enable, self.SpectrumType, self.aFileRootName,
                         self.TimeStamp.asArray()), dtype=dtype.SDCardType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.SDCardType.itemsize))
        return arr


class SpectrumCorrectionType:
    def __init__(self, data=None):
        if data is None:
            self.aSpectrumCorrect = None
        else:
            data = _prepare_array(data, dtype.SpectrumCorrectionType)
            self.aSpectrumCorrect = _field(data, "aSpectrumCorrect")

    def copy(self, data):
        data = _prepare_array(data, dtype.SpectrumCorrectionType)
        self.aSpectrumCorrect = _field(data, "aSpectrumCorrect")

    def asArray(self):
        return self.aSpectrumCorrect

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.SpectrumCorrectionType.itemsize))
        return arr


class StandAloneType:
    def __init__(self, data=None):
        if data is None:
            self.Enable = None
            self.Meas = MeasConfigType()
            self.Nmsr = None
            self.SDCard = SDCardType()
        else:
            data = _prepare_array(data, dtype.StandAloneType)
            self.Enable = _field(data, "Enable")
            self.Meas = MeasConfigType(data["Meas"])
            self.Nmsr = _field(data, "Nmsr")
            self.SDCard = SDCardType(data["SDCard"])

    def copy(self, data):
        data = _prepare_array(data, dtype.StandAloneType)
        self.Enable = _field(data, "Enable")
        self.Meas = MeasConfigType(data["Meas"])
        self.Nmsr = _field(data, "Nmsr")
        self.SDCard = SDCardType(data["SDCard"])

    def asArray(self):
        return np.array((self.Enable, self.Meas.asArray(), self.Nmsr,
                         self.SDCard.asArray()), dtype=dtype.StandAloneType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.StandAloneType.itemsize))
        return arr


class TempSensorType:
    def __init__(self, data=None):
        if data is None:
            self.aFit = None
        else:
            data = _prepare_array(data, dtype.TempSensorType)
            value = data["aFit"]
            self.aFit = value[0] if value.size == 1 else value

    def copy(self, data):
        data = _prepare_array(data, dtype.TempSensorType)
        value = data["aFit"]
        self.aFit = value[0] if value.size == 1 else value

    def asArray(self):
        return np.array(self.aFit)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype("u1")
        return arr


class TecControlType:
    def __init__(self, data=None):
        if data is None:
            self.Enable = None
            self.Setpoint = None
            self.aFit = None
        else:
            data = _prepare_array(data, dtype.TecControlType)
            self.Enable = _field(data, "Enable")
            self.Setpoint = _field(data, "Setpoint")
            self.aFit = _field(data, "aFit")

    def copy(self, data):
        data = _prepare_array(data, dtype.TecControlType)
        self.Enable = _field(data, "Enable")
        self.Setpoint = _field(data, "Setpoint")
        self.aFit = _field(data, "aFit")

    def asArray(self):
        return np.array((self.Enable, self.Setpoint, self.aFit), dtype=dtype.TecControlType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.TecControlType.itemsize))
        return arr


class ProcessControlType:
    def __init__(self, data=None):
        if data is None:
            self.AnalogLow = None
            self.AnalogHigh = None
            self.DigitalLow = None
            self.DigitalHigh = None
        else:
            data = _prepare_array(data, dtype.ProcessControlType)
            self.AnalogLow = _field(data, "AnalogLow")
            self.AnalogHigh = _field(data, "AnalogHigh")
            self.DigitalLow = _field(data, "DigitalLow")
            self.DigitalHigh = _field(data, "DigitalHigh")

    def copy(self, data):
        data = _prepare_array(data, dtype.ProcessControlType)
        self.AnalogLow = _field(data, "AnalogLow")
        self.AnalogHigh = _field(data, "AnalogHigh")
        self.DigitalLow = _field(data, "DigitalLow")
        self.DigitalHigh = _field(data, "DigitalHigh")

    def asArray(self):
        return np.array((self.AnalogLow, self.AnalogHigh,
                         self.DigitalLow, self.DigitalHigh),
                        dtype=dtype.ProcessControlType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.ProcessControlType.itemsize))
        return arr


class DeviceConfigType:
    def __init__(self, data=None):
        if data is None:
            self.prefix = None
            self.Len = None
            self.ConfigVersion = None
            self.aUserFriendlyId = None
            self.Detector = DetectorType()
            self.Irradiance = IrradianceType()
            self.Reflectance = SpectrumCalibrationType()
            self.SpectrumCorrect = SpectrumCorrectionType()
            self.StandAlone = StandAloneType()
            self.aTemperature = [TempSensorType()]
            self.TecControl = TecControlType()
            self.ProcessControl = ProcessControlType()
            self.aReserved = None
        else:
            data = _prepare_array(data, dtype.DeviceConfigType)
            self.prefix = _field(data, "prefix")
            self.Len = _field(data, "Len")
            self.ConfigVersion = _field(data, "ConfigVersion")
            self.aUserFriendlyId = _field(data, "aUserFriendlyId")
            self.Detector = DetectorType(data["Detector"])
            self.Irradiance = IrradianceType(data["Irradiance"])
            self.Reflectance = SpectrumCalibrationType(data["Reflectance"])
            self.SpectrumCorrect = SpectrumCorrectionType(data["SpectrumCorrect"])
            self.StandAlone = StandAloneType(data["StandAlone"])
            self.aTemperature = [TempSensorType(item) for item in data["aTemperature"][0]]
            self.TecControl = TecControlType(data["TecControl"])
            self.ProcessControl = ProcessControlType(data["ProcessControl"])
            self.aReserved = _field(data, "aReserved")

    def copy(self, data):
        data = _prepare_array(data, dtype.DeviceConfigType)
        self.prefix = _field(data, "prefix")
        self.Len = _field(data, "Len")
        self.ConfigVersion = _field(data, "ConfigVersion")
        self.aUserFriendlyId = _field(data, "aUserFriendlyId")
        self.Detector = DetectorType(data["Detector"])
        self.Irradiance = IrradianceType(data["Irradiance"])
        self.Reflectance = SpectrumCalibrationType(data["Reflectance"])
        self.SpectrumCorrect = SpectrumCorrectionType(data["SpectrumCorrect"])
        self.StandAlone = StandAloneType(data["StandAlone"])
        self.aTemperature = [TempSensorType(item) for item in data["aTemperature"][0]]
        self.TecControl = TecControlType(data["TecControl"])
        self.ProcessControl = ProcessControlType(data["ProcessControl"])
        self.aReserved = _field(data, "aReserved")

    def tempAsArray(self):
        arrays = [sensor.aFit for sensor in self.aTemperature if sensor.aFit is not None]
        if not arrays:
            return np.array([])
        return np.concatenate([np.asarray(item).reshape(-1) for item in arrays])

    def asArray(self):
        temperatures = np.zeros(MAX_TEMP_SENSORS, dtype=dtype.TempSensorType)
        for i, sensor in enumerate(self.aTemperature[:MAX_TEMP_SENSORS]):
            if sensor.aFit is not None:
                temperatures[i]["aFit"] = sensor.aFit
        return np.array((self.prefix, self.Len, self.ConfigVersion,
                         self.aUserFriendlyId, self.Detector.asArray(),
                         self.Irradiance.asArray(), self.Reflectance.asArray(),
                         self.SpectrumCorrect.asArray(), self.StandAlone.asArray(),
                         temperatures, self.TecControl.asArray(),
                         self.ProcessControl.asArray(), self.aReserved),
                        dtype=dtype.DeviceConfigType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.DeviceConfigType.itemsize))
        return arr


class AvsIdentityType:
    def __init__(self, data=None):
        if data is None:
            self.prefix = None
            self.SwVersion = None
            self.FPGAVersion = None
            self.HwVersion = None
            self.SerialNumber = None
            self.UserFriendlyName = None
            self.Status = None
        else:
            data = _prepare_array(data, dtype.AvsIdentityType)
            for name in ("prefix", "SwVersion", "FPGAVersion", "HwVersion",
                         "SerialNumber", "UserFriendlyName", "Status"):
                setattr(self, name, _field(data, name))

    def copy(self, data):
        data = _prepare_array(data, dtype.AvsIdentityType)
        for name in ("prefix", "SwVersion", "FPGAVersion", "HwVersion",
                     "SerialNumber", "UserFriendlyName", "Status"):
            setattr(self, name, _field(data, name))

    def asArray(self):
        return np.array((self.prefix, self.SwVersion, self.FPGAVersion,
                         self.HwVersion, self.SerialNumber,
                         self.UserFriendlyName, self.Status),
                        dtype=dtype.AvsIdentityType)

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.AvsIdentityType.itemsize))
        return arr


class sony_single_measdatatype:
    def __init__(self, data=None, nPix=None):
        if data is None:
            self.prefix = np.zeros(SIZE_PREFIX, dtype="u1")
            self.timestamp = None
            self.deadpix = np.zeros(MEAS_DEAD_PIX, dtype="u2")
            self.pixels = np.zeros(nPix if nPix is not None else MEAS_PIXELS, dtype="u2")
        else:
            dtype_obj = dtype.sony_single_measdatatype(nPix)
            data = _prepare_array(data, dtype_obj)
            self.prefix = _field(data, "prefix")
            self.timestamp = _field(data, "timestamp")
            self.deadpix = _field(data, "deadpix")
            self.pixels = _field(data, "pixels")

    def copy(self, data, nPix=None):
        dtype_obj = dtype.sony_single_measdatatype(nPix)
        data = _prepare_array(data, dtype_obj)
        self.prefix = _field(data, "prefix")
        self.timestamp = _field(data, "timestamp")
        self.deadpix = _field(data, "deadpix")
        self.pixels = _field(data, "pixels")

    def asArray(self):
        return np.array((self.prefix, self.timestamp, self.deadpix, self.pixels),
                        dtype=dtype.sony_single_measdatatype(self.pixels.size))

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.sony_single_measdatatype(self.pixels.size).itemsize))
        return arr


class sony_multi_measdatatype:
    def __init__(self, data=None, nPix=None):
        if data is None:
            self.prefix = np.zeros(SIZE_PREFIX, dtype="u1")
            self.timestamp = None
            self.averages = None
            self.deadpix = np.zeros(MEAS_DEAD_PIX, dtype="u4")
            self.pixels = np.zeros(nPix if nPix is not None else MEAS_PIXELS, dtype="u4")
        else:
            dtype_obj = dtype.sony_multi_measdatatype(nPix)
            data = _prepare_array(data, dtype_obj)
            self.prefix = _field(data, "prefix")
            self.timestamp = _field(data, "timestamp")
            self.averages = _field(data, "averages")
            self.deadpix = _field(data, "deadpix")
            self.pixels = _field(data, "pixels")

    def copy(self, data, nPix=None):
        dtype_obj = dtype.sony_multi_measdatatype(nPix)
        data = _prepare_array(data, dtype_obj)
        self.prefix = _field(data, "prefix")
        self.timestamp = _field(data, "timestamp")
        self.averages = _field(data, "averages")
        self.deadpix = _field(data, "deadpix")
        self.pixels = _field(data, "pixels")

    def asArray(self):
        return np.array((self.prefix, self.timestamp, self.averages,
                         self.deadpix, self.pixels),
                        dtype=dtype.sony_multi_measdatatype(self.pixels.size))

    def asArrayUint8(self):
        arr = self.asArray()
        arr.dtype = np.dtype(("u1", dtype.sony_multi_measdatatype(self.pixels.size).itemsize))
        return arr
