/**
 * @file fs_port_custom.h
 * @brief Select Common's existing POSIX filesystem interface
 *
 * Common/fs_port.h includes this hook after declaring the filesystem types.
 * This also works when __linux__ is undefined for the proof configuration.
 **/

#ifndef _FS_PORT_CUSTOM_H
#define _FS_PORT_CUSTOM_H

#include "fs_port_posix.h"

#endif
