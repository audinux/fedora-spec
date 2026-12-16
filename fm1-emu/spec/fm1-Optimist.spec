# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Optimist
Version: 0.6.1
Release: 1%{?dist}
Summary: A synth and groove platform from SLOOP and Felucca: 14 synth engines (analog, FM6, Plaits, Juno, CZ, Prophet, CS-80, acid and more), 909 and 808 drums, and a sequencer with grid, Euclid and LFO generators. Edit it in the browser.
License: GPL-3.0
URL: https://github.com/w0ts/optimist
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/optimist-0.6.1.fwsc

%description
A synth and groove platform from SLOOP and Felucca: 14 synth engines (analog, FM6, Plaits, Juno, CZ, Prophet, CS-80, acid and more), 909 and 808 drums, and a sequencer with grid, Euclid and LFO generators. Edit it in the browser.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 16 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.1-1
- update to Wed Dec 16 2026-1