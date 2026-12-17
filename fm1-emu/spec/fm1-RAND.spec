# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-RAND.webp

Name: fm1-RAND
Version: 1.2.0
Release: 1%{?dist}
Summary: A raw percussion synth after the EDGE and DFAM: a Moog-style ladder filter, two VCOs with FM and sync, eight steps with a pitch and a velocity knob each, a clock that speeds up until the rhythm becomes a tone, and a patchbay on the keys with delay, reverb and crush.
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/RAND
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rand-1.2.0.fwsc

%description
A raw percussion synth after the EDGE and DFAM: a Moog-style ladder filter, two VCOs with FM and sync, eight steps with a pitch and a velocity knob each, a clock that speeds up until the rhythm becomes a tone, and a patchbay on the keys with delay, reverb and crush.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1
- update to Thu Dec 17 2026-1