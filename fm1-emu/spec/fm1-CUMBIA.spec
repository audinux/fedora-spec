# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-CUMBIA.webp

Name: fm1-CUMBIA
Version: 1.0.5
Release: 1%{?dist}
Summary: A cumbia generator in the Monterrey Colombian tradition: roll the die for a new song with accordion, bass, guacharaca and congas, throw in sonidero shouts with echo, and slow it all down like a cumbia rebajada. Tribute to Celso Piña and Sonido Dueñez.
License: GPL-3.0
URL: https://github.com/alandaf-lab/cumbia-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/cumbia-1.0.5.fwsc

%description
A cumbia generator in the Monterrey Colombian tradition: roll the die for a new song with accordion, bass, guacharaca and congas, throw in sonidero shouts with echo, and slow it all down like a cumbia rebajada. Tribute to Celso Piña and Sonido Dueñez.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.5-1
- update to Thu Dec 17 2026-1