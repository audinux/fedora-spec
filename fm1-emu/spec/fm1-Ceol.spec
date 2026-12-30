# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Ceol.webp

Name: fm1-Ceol
Version: 1.0.1
Release: 1%{?dist}
Summary: Irish traditional music: 18 jigs, reels, hornpipes and polkas on tin whistle, harp, fiddle, accordion and uilleann pipes, with drones and bodhrán. Practice mode waits for each of your notes and speeds up as you improve.
License: GPL-3.0
URL: https://github.com/cl3m/ceol
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ceol-1.0.1.fwsc

%description
Irish traditional music: 18 jigs, reels, hornpipes and polkas on tin whistle, harp, fiddle, accordion and uilleann pipes, with drones and bodhrán. Practice mode waits for each of your notes and speeds up as you improve.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1