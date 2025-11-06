import math
import commands2
import wpilib
import wpilib.drive
import wpimath.kinematics
import wpimath.geometry
from wpilib import SmartDashboard

import xrp

class Drivetrain:

    PULSE_PER_REVOLUTION = 585.0 # Got the number from example code 
    WHEEL_RADIUS = 6.009 #In cm

    def __init__(self) -> None:
        super().__init__()
        #XRP left motor and right motor
        self.leftMotor = xrp.XRPMotor(0)
        self.rightMotor = xrp.XRPMotor(1)
        self.rightMotor.setInverted(True)
        
        # The XRP has onboard encoders that are hardcoded
        # to use DIO pins 4/5 and 6/7 for the left and right
        self.leftEncoder = wpilib.Encoder(4, 5)
        self.rightEncoder = wpilib.Encoder(6, 7)

        #Total distance in 1 rotation / total pulses in 1 rotation
        distancePerPulse = self.WHEEL_RADIUS * 2 * math.pi / self.PULSE_PER_REVOLUTION
        self.leftEncoder.setDistancePerPulse(distancePerPulse)
        self.rightEncoder.setDistancePerPulse(distancePerPulse)

        # And an onboard gyro (and you have to power on your XRP when it is on flat surface)
        self.gyro = xrp.XRPGyro()
        self.accelerometer = wpilib.BuiltInAccelerometer()
        self.reflectanceSensor = xrp.XRPReflectanceSensor()
        self.distanceSensor = xrp.XRPRangefinder()

        #Need to reset encoders and gyro before setting up differential drive odometry
        self.resetEncoders()
        self.resetGyro()

        self.drive = wpilib.drive.DifferentialDrive(self.leftMotor, self.rightMotor)

        #Around Z-Axis because no rotation on other axis; robot can only rotate left or right
        self.odometry = wpimath.kinematics.DifferentialDriveOdometry(wpimath.geometry.Rotation2d.fromDegrees(self.gyro.getAngleZ()),self.getLeftMotorDistance(),self.getRightMotorDistance())

    def periodic(self) -> None:
        heading = wpimath.geometry.Rotation2d.fromDegrees(self.gyro.getAngleZ())
        pose = self.odometry.update(heading,self.getLeftMotorDistance(), self.getRightMotorDistance())
    
    def resetEncoders(self) -> None:
        self.leftEncoder.reset()
        self.rightEncoder.reset()
    
    def resetGyro(self) -> None:
        self.gyro.reset()

    def resetOdometry(self, pose: wpimath.geometry.Pose2d = wpimath.geometry.Pose2d()) -> None:
        self.resetGyro()
        self.resetEncoders()
        heading = wpimath.geometry.Rotation2d.fromDegrees(self.gyro.getAngleZ())
        self.odometry.resetPosition(heading, self.getLeftMotorDistance(), self.getRightMotorDistance(), pose)
        

    def arcadeDrive(self, fwd: float, rot: float) -> None:
        """
        Drive the robot with arcade controls
        fwd: the forward movement of the robot
        rot: the rotation of the robot
        """
        print("Driving!")
        self.drive.arcadeDrive(fwd,rot)

    def stop(self) -> None:
        self.drive.arcadeDrive(0,0)

    def getLeftMotorDistance(self) -> float:
        return self.leftEncoder.getDistance()
    
    def getRightMotorDistance(self) -> float:
        #Right motor is in inversed
        return -self.rightEncoder.getDistance()
    