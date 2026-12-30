# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-B3_ORGAN.webp

Name: fm1-B3_ORGAN
Version: 0.8.1
Release: 1%{?dist}
Summary: A B3 tonewheel organ computed from setBfree's own data: 91 wheels, drawbars for three manuals, key click, vibrato and chorus, percussion, overdrive, reverb, a Leslie and an output equalizer. All 110 setBfree programs, 16 of your own, and a web editor that reads and stores the FM-1's sound.
License: GPL-3.0
URL: https://github.com/R-Jeb/setBfree-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/b3organ-0.8.1.fwsc

%description
A B3 tonewheel organ computed from setBfree's own data: 91 wheels, drawbars for three manuals, key click, vibrato and chorus, percussion, overdrive, reverb, a Leslie and an output equalizer. All 110 setBfree programs, 16 of your own, and a web editor that reads and stores the FM-1's sound.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.1-1
- update to Wed Dec 30 2026-1