%define upstream_name pystray
%define pypi_name pystray
# skip reqs for macOS
%add_python3_req_skip AppKit
%add_python3_req_skip Foundation
%add_python3_req_skip PyObjCTools.MachSignals
%add_python3_req_skip objc

Name: python3-module-pystray
Version: 0.19.5
Release: alt1

Summary: Provides systray integration
Group: Development/Python3
License: LGPL-3.0-or-later
Url: https://github.com/moses-palmer/pystray
VCS: https://github.com/moses-palmer/pystray
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools

%description
%summary.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.rst
%python3_sitelibdir/pystray/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sat Nov 21 2026 Maxim Olyunin <kislyipi@altlinux.org> 0.19.5-alt1
- Initial build for ALT Linux.
