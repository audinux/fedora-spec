# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Oxide.webp

Name: fm1-Oxide
Version: 1.4
Release: 1%{?dist}
Summary: Two tape loops that slowly forget what you played. Play 14 instruments, let AUTO compose a phrase or load your own recording. Freeze, reverse or bounce the tapes from the HOME menu, or let Journey and Endless play a slowly changing piece by themselves.
License: GPL-3.0
URL: https://github.com/toonvank/fm1-oxide
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/oxide-1.4.fwsc

%description
Two tape loops that slowly forget what you played. Play 14 instruments, let AUTO compose a phrase or load your own recording. Freeze, reverse or bounce the tapes from the HOME menu, or let Journey and Endless play a slowly changing piece by themselves.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4-1
- update to Wed Dec 30 2026-1