# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# fm1-TALA.webp

Name: fm1-TALA
Version: 1.2
Release: 1%{?dist}
Summary: Play 13 instruments over a shruti box, tanpura drones and 20 tabla rhythms. Connect notes with legato and slides, add andolan, gamak or vibrato, and save your compositions, favorite scales and effects in three named sessions.
License: MPL-2.0
URL: https://github.com/krachmaninoff/TALA-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tla-1.2.fwsc

%description
Play 13 instruments over a shruti box, tanpura drones and 20 tabla rhythms. Connect notes with legato and slides, add andolan, gamak or vibrato, and save your compositions, favorite scales and effects in three named sessions.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2-1
- update to Sun Dec 27 2026-1