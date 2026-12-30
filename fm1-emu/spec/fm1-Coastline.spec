# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Coastline.webp

Name: fm1-Coastline
Version: 0.1.8
Release: 1%{?dist}
Summary: Four West Coast mono voices, each an oscillator with overtones, a wavefolder, two envelopes and a low-pass gate, played by eight polymetric step-sequencer lanes in twelve scenes. A patch matrix, four LFOs, Perform and Macro pages, a delay and a plate reverb.
License: MPL-2.0
URL: https://github.com/rogerkl/coastline
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/coastline-0.1.8.fwsc

%description
Four West Coast mono voices, each an oscillator with overtones, a wavefolder, two envelopes and a low-pass gate, played by eight polymetric step-sequencer lanes in twelve scenes. A patch matrix, four LFOs, Perform and Macro pages, a delay and a plate reverb.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.8-1
- update to Wed Dec 30 2026-1