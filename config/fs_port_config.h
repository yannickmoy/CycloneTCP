/**
 * @file fs_port_config.h
 * @brief POSIX file system abstraction layer configuration
 *
 * Provided so that CycloneTCP can be built standalone with the Makefile at
 * the root of this repository (ftp_server/http_server pull in Common's
 * fs_port.h). Selects Common's POSIX filesystem backend, including when
 * the proof build suppresses host operating-system predefined macros.
 **/

#ifndef _FS_PORT_CONFIG_H
#define _FS_PORT_CONFIG_H

//Use the custom-port hook to select the existing POSIX port explicitly.
#define USE_CUSTOM_FS

#endif
