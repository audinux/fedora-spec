# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-HAKKE.webp

Name: fm1-HAKKE
Version: 1.0.1
Release: 1%{?dist}
Summary: A 90s Rotterdam gabber groovebox with techno sounds as an option. Ten-part 16-step sequencer, eight songs that save, twelve two-bar drops or random, random tonal patterns, per-sound delay, reverb, pan and kick pump, and black-key performance effects. All sounds synthesized.
License: MPL-2.0
URL: https://github.com/Lazersnake21/hakke
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hakke-1.0.1.fwsc

%description
A 90s Rotterdam gabber groovebox with techno sounds as an option. Ten-part 16-step sequencer, eight songs that save, twelve two-bar drops or random, random tonal patterns, per-sound delay, reverb, pan and kick pump, and black-key performance effects. All sounds synthesized.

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