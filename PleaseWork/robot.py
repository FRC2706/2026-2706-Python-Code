#!/usr/bin/env python3
#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import wpilib
import wpilib.drive
import xrp
import drivetrain

class MyRobot(wpilib.TimedRobot):
    def robotInit(self):
        """
        This function is called upon program startup and
        should be used for any initialization code.
        """
        #Xbox controller
        self.controller = wpilib.XboxController(0)
        print("initialised")

        #Drivetrain (2 motors, 2 encoders, gyro)
        self.drivetrain = drivetrain.Drivetrain()

    def autonomousInit(self):
        """This function is run once each time the robot enters autonomous mode."""
       

    def autonomousPeriodic(self):
        """This function is called periodically during autonomous."""

      

    def teleopInit(self):
        """This function is called once each time the robot enters teleoperated mode."""
        print(self.drivetrain.drive)

    def teleopPeriodic(self):
        """This function is called periodically during teleoperated mode."""
        fwd_speed = -self.controller.getRawAxis(1)
        turn_speed = self.controller.getRawAxis(0)
        self.drivetrain.arcadeDrive(fwd=fwd_speed,rot=turn_speed)
        self.drivetrain.periodic()
        #print(fwd_speed,turn_speed)
       
       

    def testInit(self):
        """This function is called once each time the robot enters test mode."""

    def testPeriodic(self):
        """This function is called periodically during test mode."""


if __name__ == "__main__":
    wpilib.run(MyRobot)