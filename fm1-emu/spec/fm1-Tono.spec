# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Tono.webp

Name: fm1-Tono
Version: 0.98
Release: 1.opt%{?dist}
Summary: Turn the FM-1 into a four-layer ambient instrument. Tap in a drum pattern, let the pad and drone evolve in Auto, or catch a bass phrase and edit its notes while the other layers play.
License: GPL-3.0
URL: https://github.com/pietrobolcato/tono
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tono-0.98-opt.fwsc

%description
Turn the FM-1 into a four-layer ambient instrument. Tap in a drum pattern, let the pad and drone evolve in Auto, or catch a bass phrase and edit its notes while the other layers play.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.98-1.opt
- update to Wed Dec 30 2026-1