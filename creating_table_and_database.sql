create database MeetingSummarizerDB;

use MeetingSummarizerDB;

CREATE TABLE UploadedFiles (
    MeetingID     VARCHAR(100) PRIMARY KEY,
    FileName      NVARCHAR(255),
    FilePath      NVARCHAR(MAX),
    Transcript    NVARCHAR(MAX),
    Summary       NVARCHAR(MAX),
    ActionPoints  NVARCHAR(MAX),
    CreatedAt     DATETIME DEFAULT GETDATE()
);
