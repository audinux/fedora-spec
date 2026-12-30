# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Ison.webp

Name: fm1-Ison
Version: 1.2
Release: 1%{?dist}
Summary: A two-voice drone to sing or play over: a slow swarm of detuned wavetable oscillators and a vowel choir whose singers breathe, each on their own. Ten scales with Hijaz and Bhairav, a chord sequencer, three LFOs and shimmer reverb. Also a Mac app and AU, VST3 and CLAP plugins.
License: MPL-2.0
URL: https://github.com/Akashic-Trance-Machines/Ison
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ison-1.2.fwsc

%description
A two-voice drone to sing or play over: a slow swarm of detuned wavetable oscillators and a vowel choir whose singers breathe, each on their own. Ten scales with Hijaz and Bhairav, a chord sequencer, three LFOs and shimmer reverb. Also a Mac app and AU, VST3 and CLAP plugins.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2-1
- update to Wed Dec 30 2026-1