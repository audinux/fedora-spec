# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AutoJam_FM-1.webp

Name: fm1-AutoJam_FM-1
Version: 1.5.0
Release: 1%{?dist}
Summary: Play a phrase and hear a four-track band answer in one of 17 styles. Change each track's sound, build drum patterns and watch the notes and chord changes on Moon Jam's live circle of fifths.
License: GPL-3.0
URL: https://github.com/nasonliu/AutoJam-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/autojamfm1-1.5.0.fwsc

%description
Play a phrase and hear a four-track band answer in one of 17 styles. Change each track's sound, build drum patterns and watch the notes and chord changes on Moon Jam's live circle of fifths.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.0-1
- update to Wed Dec 30 2026-1