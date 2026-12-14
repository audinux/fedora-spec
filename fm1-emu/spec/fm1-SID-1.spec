# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-SID-1
Version: 1.0.1
Release: 1%{?dist}
Summary: The Commodore 64's SID chip, twice for six voices. Its web app edits patches and takes them straight from .sid game music files.
License: GPL-3.0
URL: https://github.com/putchdev/sid-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sid1-1.0.1.fwsc

%description
The Commodore 64's SID chip, twice for six voices. Its web app edits patches and takes them straight from .sid game music files.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Mon Dec 14 2026-1