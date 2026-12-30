# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-JamesOS.webp

Name: fm1-JamesOS
Version: 1.1
Release: 1.ptr.9256%{?dist}
Summary: A groovebox for the FM-1: three polyphonic synth tracks on 24 Plaits engines (virtual analog, wavetable, two-operator FM, six-operator FM with DX7 banks, granular, physical modelling, speech, chiptune), a four-lane drum kit, a step sequencer and a song arranger, with 128 starting sounds.
License: GPL-3.0
URL: https://github.com/aarongrando/jamesos
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/jamesos-1.1-ptr-9256.fwsc

%description
A groovebox for the FM-1: three polyphonic synth tracks on 24 Plaits engines (virtual analog, wavetable, two-operator FM, six-operator FM with DX7 banks, granular, physical modelling, speech, chiptune), a four-lane drum kit, a step sequencer and a song arranger, with 128 starting sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1.ptr.9256
- update to Wed Dec 30 2026-1