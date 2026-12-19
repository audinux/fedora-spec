# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-DCO-2.webp

Name: fm1-DCO-2
Version: 1.0.0
Release: 1%{?dist}
Summary: A six-voice DCO synthesizer after the Roland Alpha Juno-2: the OS's own arithmetic, the DCO, the IR3R05 filter and the chorus, 512 tones in eight banks, an arpeggiator, a sequencer and chord mode, Ableton Link over Wi-Fi. Its page edits it and loads your own JU-2 OS ROM.
License: GPL-3.0
URL: https://github.com/fredconte-code/dco-2
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dco2-1.0.0.fwsc

%description
A six-voice DCO synthesizer after the Roland Alpha Juno-2: the OS's own arithmetic, the DCO, the IR3R05 filter and the chorus, 512 tones in eight banks, an arpeggiator, a sequencer and chord mode, Ableton Link over Wi-Fi. Its page edits it and loads your own JU-2 OS ROM.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Sat Dec 19 2026-1